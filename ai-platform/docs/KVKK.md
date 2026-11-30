# KVKK tasarımı

Platformun KVKK yaklaşımı tek cümleyle: **kişisel veri, kişinin bilgisayarından maskelenmeden çıkmaz; sunucu
şirket içindedir; hiçbir veri internete gitmez; her çağrı denetim günlüğüne yazılır; ERP'ye otomatik yazma yoktur.**

## Veri akışı

```
çalışan PC                                   GPU sunucu (şirket içi)
──────────                                   ──────────────────────
metin ──► KVKK Kalkanı ──► maskeli metin ───► modül / ana model ───► maskeli yanıt
            │  eşleme (mapping_id)                                        │
            │  yalnız PC'de, şifreli, süreli                               │
            └──────────────────────── geri açma (unmask) ◄────────────────┘
```

- **Kural tabanlı tanıyıcılar** (`kvkk/recognizers.py`): TCKN (11 hane + sağlama algoritması), VKN (10 hane +
  sağlama), TR IBAN (mod-97), telefon, e-posta, plaka. Sağlama algoritmaları yanlış pozitifleri düşürür.
- **Varlık tanıma** (GLiNER multi-PII, Apache-2.0): ad-soyad, adres, kurum, doğum tarihi, sağlık bilgisi gibi
  serbest metin varlıkları. Etiketler ayarlanabilir.
- **Yer tutucular** tutarlıdır (`<KISI_1>` aynı kişi için aynı kalır), böylece model bağlamı kaybetmez.
- **Eşleme** `mask_mappings` tablosunda, eşlemeye özel bir anahtarla şifreli ve **süreli** tutulur (aşağıda).
  Sunucuya `mapping_id` gönderilmez.
- Maskeleme zorunluluğu modül kataloğunda bildirilir (`kvkk.masking_required`); yerel çalışan modüllerde
  (hesap motoru, Docling, sınıflandırma) metin bilgisayarı terk etmediği için zorunlu değildir.

## Süreli anonimleştirme (süreli eşleme)

Veriyi belirli bir süre takma adlarla işleyip o süre içinde "bu takma ad kimdi?" sorusunu yanıtlayabilmek, süre
dolunca da bu bağı kalıcı olarak koparmak için her maskelemeye bir ömür verilir.

```bash
# 1 saatlik eşlemeyle maskele (60 sn – AIP_MASK_MAX_TTL_SECONDS arası)
curl -s localhost:8080/api/kvkk/mask -H 'Content-Type: application/json' \
  -d '{"text": "Ayşe Yılmaz, TCKN 10000000146, 0532 123 45 67", "ttl_seconds": 3600}'
# → {"masked_text": "<KISI_1>, TCKN <TCKN_1>, <TELEFON_1>", "mapping_id": "m_…",
#    "meta": {"expires_at": "2026-11-30T13:00:00Z", "ttl_seconds": 3600, …}}

# Kayıt listesi (ERP satırları): aynı kişi her kayıtta aynı takma adı alır
curl -s localhost:8080/api/kvkk/mask -H 'Content-Type: application/json' \
  -d '{"data": [{"musteri": "Ayşe", "not": "…"}, …], "ttl_seconds": 3600}'

# Süre içinde geri aç (modelin maskeli yanıtı veya maskeli veri)
curl -s localhost:8080/api/kvkk/unmask -H 'Content-Type: application/json' \
  -d '{"text": "<KISI_1> için iade onaylandı", "mapping_id": "m_…"}'
# → {"text": "Ayşe Yılmaz için iade onaylandı", "remaining_seconds": 3412}

curl -s localhost:8080/api/kvkk/mappings/m_…          # durum: active / destroyed, kalan süre, varlık sayıları
curl -s -X DELETE localhost:8080/api/kvkk/mappings/m_… # süreyi beklemeden hemen imha
```

- Süre dolunca geri açma **410 `mapping_expired`** döner; maskeli veri bundan sonra kimseyle eşleştirilemez.
- Var olan bir eşlemeye (`mapping_id` vererek) yeni metin eklenebilir; aynı kişi aynı takma adı alır, **süre uzamaz**.
- Süpürücü (`AIP_MASK_SWEEP_SECONDS`, varsayılan 30 sn) süresi dolan eşlemeleri, geri açma istenmese de imha eder.
- **Kripto-silme:** her eşleme kendine özel rastgele bir anahtarla şifrelenir; anahtarlar ayrı bir dosyada
  (`data_dir/kvkk_anahtarlar.db`, izin 0600, `secure_delete`) durur. İmhada şifreli içerik boşaltılır ve anahtar
  silinir: veritabanının süre dolmadan alınmış yedeği bile çözülemez.
- **Yedekleme:** `kvkk_anahtarlar.db` yedeklenmemelidir (veya yedeğin ömrü eşleme süresinden kısa tutulmalıdır);
  yedeklenirse imha, yedeğin ömrü kadar gecikir.
- İmha kaydı (tombstone) kalır: kimlik, oluşturan kullanıcı, oluşturma/bitiş/imha zamanı, imha nedeni
  (`expired` / `manual` / `purge`) ve varlık sayıları — kişisel veri içermez. Hesap verebilirlik için yeterlidir.
- **Hukuki not:** süre boyunca veri **takma adlı** (pseudonymized) veridir ve KVKK kapsamında kişisel veri sayılır.
  Eşleme imha edildikten sonra maskeli veri, içinde başka tanımlayıcı kalmadıysa anonim hâle gelir; serbest metinde
  NER'in kaçırdığı dolaylı tanımlayıcılar (unvan, olay ayrıntısı) olabileceği için çıktı yine örneklemle denetlenmelidir.
- Demo ERP'deki **KVKK Göstergesi** ekranında süre seçimi, geri sayım, geri açma ve "Hemen imha et" uygulamalı görülür.

## İlkeler ve teknik karşılıkları

| İlke | Karşılığı |
| --- | --- |
| Veri yerelliği | Tüm modeller şirket içi sunucuda; dış ağ yalnız kurulumda (model indirme) gerekir; sonrası kapatılabilir |
| Veri minimizasyonu | İstemci tarafı maskeleme; sunucu yalnız maskeli metin görür |
| Amaç sınırlaması | Her modülün `kvkk.purpose` alanı VERBİS envanter kalemidir; mağaza kartında görünür |
| Özel nitelikli veri | `kvkk.special_categories=true` modüller (OCR, ses, KVKK Kalkanı) arayüzde ayrıca uyarır; sağlık/sendika/din etiketleri GLiNER'da açık |
| Aydınlatma ve rıza | Ses kaydı modülü açık rıza ister (kurulum sihirbazı not düşer); ses klonlama platformda yoktur |
| Denetim izi | `audit_log`: zaman, kullanıcı, modül, eylem, model, süre, maskelenen varlık sayısı, durum, içerik özeti (hash). İçerik yazılmaz |
| Saklama ve imha | Eşlemeler kendi süreleri dolunca kripto-silmeyle imha edilir (süpürücü + `destroy_expired`); günlükler `AIP_AUDIT_RETENTION_DAYS` sonunda silinir (`purge_expired`) |
| İnsan gözetimi | ERP'ye yazan her eylem `approvals` kuyruğunda; finans hesapları deterministik kodda; ajanın yazma araçları onaylı |
| Erişim kontrolü | Rol tabanlı yetki (Kullanıcı / Onaylayıcı / Yönetici); scrypt parola özeti, anahtarlar yalnız özetle saklanır; dört göz onayı; hatalı giriş kilidi; giriş, çıkış ve yetki değişiklikleri denetim günlüğünde |
| Tedarik güvenliği | Katalogdaki her model HF API ile doğrulandı (`docs/model_dogrulama_2026-11-08.json`); yalnız safetensors/GGUF, pickle yok; lisans sınıfı `noncommercial` olan model kataloğa giremez (şema reddeder) |
| Kötüye kullanım | Güvenlik Denetimi modülü (Granite Guardian) prompt injection ve politika dışı istekleri geçitte durdurur |

## Müşteri bazında doldurulacaklar

1. Veri işleme envanteri: kurulu modüllerin `purpose`, `data_categories`, `retention_days` alanlarından
   `GET /api/audit/summary` ve katalog ile üretilir.
2. Aydınlatma metni ekleri: yapay zekâ destekli işleme, ses kaydı, görüntü işleme maddeleri.
3. Erişim matrisi: ERP rolleri → modül paketi (Finans → Finans Analisti vb.).
4. Saklama süresi kararı: `AIP_AUDIT_RETENTION_DAYS` (varsayılan 30); eşleme ömrü `AIP_MASK_DEFAULT_TTL_SECONDS` ve üst sınırı
   `AIP_MASK_MAX_TTL_SECONDS`.
5. Sızma testi: Güvenlik Denetimi test seti ile düzenli tarama.

## Platformun yapmadıkları

- Kişisel veriyi internete, bulut API'lerine veya üçüncü tarafa göndermez.
- ERP'ye onaysız yazmaz.
- Finansal sonuçları modele hesaplatmaz.
- Ses klonlamaz, biyometrik veri işlemez.
