# S03 — Güvenlik incelemesi, tur 1

İnceleme tarihi: 30.11.2026 · Kapsam: `canli-ceviri/sunucu/`, `canli-ceviri/CanliCeviri/` (Bulut, Abonelik, Durum,
Anahtarlik, Tanilama, Geliştirici bölümü, Kota), `.github/workflows/canli-ceviri-*.yml`, `scripts/abonelik-kur.py`.
Kod değiştirilmedi. Kanıt testleri depo dışındaki bir kopyada koştu:
`/tmp/claude-0/-home-user-Deneme/1d4123f1-7fd7-5639-b949-655064b39493/scratchpad/guvenlik/test/guvenlik.test.ts`
(12 test; sunucunun kendi 71 testi de o kopyada geçti; `npm audit` 0 bulgu).

## Özet

- **Genel yargı:** Sunucu yolu sağlam. Abone olmayan biri bu sunucudan anahtar alamıyor; ücretli abone süre olarak
  kotasını (dönemde 160 dk) aşamıyor. İmza doğrulamasında, yarışta ve dönem anahtarında açık bulamadım.
- **Bakiye bugün ne kadar korunuyor:** Mağaza yapısı + sunucu yolunda iyi. En zayıf halka sunucu değil, **iç test
  yapısı**: sunucunun koruduğu uzun ömürlü anahtarın **aynısı** TestFlight yapısına düz dizge olarak gömülüyor.
- **Risk 1 (Engel):** İç test yapısının (abonelik yok + gömülü anahtar) App Store incelemesine ya da dış teste
  gitmesini engelleyen teknik bir şey yok. Varsayılan `ic_test=true` ve `docs/yayin.md` varsayılanla yükleyip
  incelemeye göndermeyi anlatıyor. Tek yanlış seçim bütün korumayı boşa çıkarır.
- **Risk 2 (Önemli):** Sandbox işlemleri ücretsiz ve **toplam sınır yok**: her sandbox kimliği her gün 30 dk alır.
  Ayrıca bir dilimin dolar maliyeti, istemci Soniox'a en büyük `context`'i gönderirse varsayılanın yaklaşık 6 katı
  olabilir (belgeye dayalı; canlıda ölçülmedi). Soniox'ta bütçe tavanı son savunma hattıdır; kurulu mu, göremedim.
- **Risk 3 (Önemli):** Hizmet kolayca durdurulabilir (bakiye değil, erişilebilirlik): ücretsiz Cloudflare planı,
  her istekte Durable Object çağrısı, atlatılabilen IP sınırı ve tek abonenin Soniox'un eşzamanlılık sınırını
  doldurabilmesi.
- Bulgu sayısı: **1 Engel, 5 Önemli, 8 Öneri.**

---

## Bulgular

### E1 — İç test yapısı mağazaya gidebilir; içindeki anahtar sunucunun anahtarıyla aynı

- **Önem:** Engel (mağazaya ilk gönderimden önce mutlaka).
- **Yer:**
  - `.github/workflows/canli-ceviri-testflight.yml:23-27` (`ic_test` varsayılanı `true`), `:100-140` (gömme;
    `:102` `secrets.SONIOX_API_KEY`, `:138` dosyaya yazma), `:155` (`DENEME`), `:195-206` (yükleme).
  - `.github/workflows/canli-ceviri-sunucu.yml:105,173,179`: sunucuya verilen de **aynı** `secrets.SONIOX_API_KEY`.
  - `canli-ceviri/scripts/ExportOptions.plist`: iki yapı türü için aynı; "yalnız dahili test" işareti yok.
  - `canli-ceviri/docs/yayin.md:106` ("Run workflow → Run workflow", yani varsayılanla) ve `:118-136` (7. adım:
    incelemeye gönder). `ic_test=false` hiçbir yerde geçmiyor.
  - `CanliCeviri/Bulut/GomuluAnahtar.swift:4`, `Anahtarlik.swift:81-90`, `Durum.swift:324-330`.
- **Senaryo:** Proje sahibi kılavuzu izler: iş akışını varsayılanla çalıştırır, TestFlight'ta dener, aynı yapıyı
  incelemeye gönderir. İki yapı da aynı paket kimliği ve aynı uygulama kaydıyla yüklenir; aralarındaki tek fark yapı
  numarasıdır. Onaylanırsa mağazadaki uygulama (a) aboneliksiz çalışır, (b) uzun ömürlü Soniox anahtarını taşır.
  Anahtarı dosyadan çıkaran biri sunucuyu, kotayı ve aboneliği tamamen atlar. Aynı sonuç, iç test yapısı dış
  TestFlight grubuna ya da herkese açık bağlantıya eklenirse de doğar.
- **Dolar etkisi (en kötü):** Soniox bakiyesinin tamamı (otomatik ödeme açıksa üstü). Anahtarla sınır yalnız
  Soniox'un hesap sınırlarıdır: 10 eşzamanlı akış ≈ günde 43 $; her akış başında 8.000 token'lık `context`
  gönderilirse kuramsal olarak dakikada 100 istek × 0,032 $ ≈ saatte 190 $ (fiyat sayfasına göre hesap; ölçülmedi).
- **Kanıt:** Kod izi (yukarıdaki satırlar). Mağaza yapısında dosyanın boş olduğu denetleniyor (`testflight.yml:108-116`)
  ama iç test yapısının mağazaya gitmesini durduran bir denetim yok. Bugün risk düşük: yapılar yalnız proje sahibinin
  TestFlight'ında. Risk, ilk mağaza gönderiminde ve ilk dış test grubunda gerçekleşir.
- **Düzeltme önerisi:**
  1. İç test yapısında dışa aktarma ayarına `testFlightInternalTestingOnly = true` ekleyin (iş akışı `IC_TEST=true`
     iken `PlistBuddy` ile). Apple böyle işaretli yapıyı dış teste ve mağazaya **göndertmez**. (Xcode 15+; bu
     ortamda derlenip denenmedi.)
  2. `ic_test` varsayılanını `false` yapın (güvenli varsayılan) ya da iki ayrı iş akışına bölün.
  3. İç test için **ayrı** bir gizli değer (`SONIOX_API_KEY_IC_TEST`) ve Soniox'ta ayrı, düşük aylık bütçeli (ör. 5 $)
     bir proje kullanın. Sunucunun anahtarı hiçbir uygulama dosyasına girmesin.
  4. Şu anki anahtarı mağaza yayınından önce **döndürün**: bugüne dek yüklenen iç test yapılarının içinde duruyor.
  5. Daha iyisi: gömülü anahtarı tümden kaldırın. TestFlight'ta satın alma ücretsizdir (Sandbox); iç test de mağaza
     yapısıyla ve sunucudan anahtarla yapılabilir. Böylece denenen şey, yayımlanan şeyin aynısı olur.
  6. `docs/yayin.md` 5. ve 7. adımına "incelemeye yalnız `ic_test=false` yapısı gönderilir; Tanılama başlığında
     `yapı mağaza · anahtar sunucu` yazmalı" denetimini ekleyin.

### O1 — Sandbox'ta toplam sınır yok; kimlik başına her gün 30 dakika, süresiz

- **Önem:** Önemli.
- **Yer:** `sunucu/src/uygulama.ts:175-187` (sayaç yalnız `originalTransactionId` başına), `sunucu/wrangler.toml:21,25`,
  `sunucu/src/abonelik.ts:35-36`.
- **Senaryo:** Sandbox işlemi ödeme gerektirmez. Apple'ın belgesine göre üretebilenler: proje sahibinin sandbox
  hesapları, **her TestFlight kullanıcısı** (dış grup ve herkese açık bağlantı dahil; kendi Apple Kimliğiyle,
  ücretsiz) ve App Review. Her kimlik UTC günü başına 1800 sn alır; ertesi gün yeniden. Kimlik sayısına sınır yok.
- **Dolar etkisi:** Kimlik başına günde 0,09 $ (0,18 $/saat ile); O2'deki `context` yoluyla en kötü ~0,57 $/gün.
  Yalnız proje sahibi ve App Review varken kuruşlar. 1.000 kişilik açık TestFlight bağlantısında hepsi kotasını
  doldurursa günde ~90 $ (kötüye kullanımda ~570 $). Bu bir üst sınırdır, beklenen değer değil.
- **Kanıt:** PoC-1: aynı UTC gününde 5 ayrı sandbox kimliği toplam **9000 sn** aldı (5 × 1800). PoC-1b: aynı kimlik
  ertesi gün yeniden 1800 sn aldı.
- **Kuşku (kanıtlanamadı):** Apple, sandbox hesabının yalnız aynı geliştirici hesabının uygulamalarında çalıştığını
  yazıyor. Jailbreak'li cihazda aynı paket kimliğiyle kurulan bir yapının yabancı sandbox hesabıyla Apple imzalı
  işlem alıp alamayacağını deneyemedim. Kaynak kod herkese açık olduğu için bu yolu "kapalı" saymayın.
- **Düzeltme önerisi:**
  1. Bütün sandbox işlemleri için **tek, ortak günlük bütçe** ekleyin (ör. `SANDBOX_TOPLAM_GUNLUK_SANIYE = 7200`;
     adı sabit ikinci bir sayaç nesnesi). En kötü günlük zarar o zaman ~0,36 $ (kötüye kullanımda ~2,3 $) olur.
  2. Kimlik başına günlük bütçeyi 600–900 sn'ye indirin; inceleme için yeter.
  3. Mağaza yayınında `SANDBOX_IZINLI` **açık kalmalı**: App Review her sürümde Sandbox kullanır; kapatılırsa
     incelemede bulut motoru çalışmaz. Koruma, kapatmak değil toplam tavandır.
  4. Mağaza yapısını dış TestFlight grubuna açmadan önce bu tavan kurulmuş olsun.

### O2 — Dilimin dolar maliyeti kotanın varsaydığından büyük olabilir (belgeye dayalı kuşku)

- **Önem:** Önemli (ölçüm ve bütçe tavanı bu sprintte; canlıda doğrulanmadı).
- **Yer:** `sunucu/src/soniox.ts:26-32` (geçici anahtar yalnız süreyi ve tek kullanımı sınırlar),
  `sunucu/wrangler.toml:15-18` ve `sunucu/README.md:96-98` (bütçe hesabı: 0,18 $/saat).
- **Senaryo:** Kötü niyetli bir abone (ya da sandbox kimliği) kendi işlemini uygulamadan çıkarır, geçici anahtarla
  Soniox'a kendi başlangıç iletisiyle bağlanır. Süre sınırı tutar: Soniox "tam akış süresi" faturalar ve akış
  `max_session_duration_seconds` ile kesilir; düşülen 120 sn ile harcanabilecek ses süresi tutarlıdır. Ama geçici
  anahtar **başlangıç iletisini** sınırlamaz. Fiyat sayfasına göre `context` girdi metni olarak faturalanır
  (canlı: 4 $ / 1M token) ve en çok 8.000 token olabilir: akış başına ~0,032 $. Olağan 120 sn'lik dilim ~0,006 $.
- **Dolar etkisi (en kötü):** Dönemde 80 dilim × ~0,038 $ ≈ **abone başına haftada ~3 $** (varsayılan 0,48 $ yerine).
  Apple payından sonra kalan gelir (~3,5–4,2 $) ile başa baş: saldırgan kazanmaz, proje sahibi o aboneden
  kazanamaz. Sandbox'ta kimlik başına günde ~0,57 $ (O1 ile çarpılır).
- **Kanıt:** Kod izi + Soniox belgeleri (`authentication_temporary-api-keys.mdx`: kısıtlar yalnız `usage_type`,
  `expires_in_seconds`, `single_use`, `max_session_duration_seconds`, `client_reference_id`;
  `stt_concepts_context.mdx:262`; `pricing.html`; `stt_rt_connection-keepalive.mdx:26`). PoC-7 Soniox'a giden
  gövdeyi gösterir. Soniox'un `context`'i her akışta gerçekten faturaladığı canlıda **ölçülmedi**.
- **Düzeltme önerisi:**
  1. Soniox'ta bu proje için **aylık bütçe tavanı** koyun (O3). Bu yolun kesin tavanı odur.
  2. Bir deneme anahtarıyla ölçün: 8.000 token'lık `context` ile açılıp hemen kapatılan akışın maliyeti.
  3. Sonuç doğrulanırsa: `OTURUM_SANIYE`'yi büyütmek dönem başına akış sayısını azaltır (300 sn → 32 akış → en çok
     ~1 $/hafta), karşılığında dur-başlat israfı artar. Karar ürün sorumlusunundur.
  4. `client_reference_id` başına kullanım kayıtlarını (ayrı, yalnız "Usage and limits" izinli anahtarla) günde bir
     okuyup aykırı aboneliği engelleyen küçük bir liste düşünün.

### O3 — Soniox hesabında son savunma hattı: bütçe tavanı, dar izinli anahtar, ayrı proje

- **Önem:** Önemli (konsolu göremedim; kurulu değilse bu sprintte).
- **Yer:** Soniox Console; `sunucu/README.md:133` ("Temporary API keys ve konuşma tanıma izinleri").
- **Senaryo:** Anahtar herhangi bir yoldan sızarsa (E1, GitHub gizli değeri, Cloudflare belirteci) ya da O1/O2
  beklenenden büyük çıkarsa zararı sınırlayan tek şey Soniox'taki ayarlardır.
- **Dolar etkisi:** Tavan yoksa bakiyenin tamamı; tavan varsa en çok tavan.
- **Kanıt:** Belgeler: `api-reference_errors.mdx:532-558` (kuruluş ve proje aylık bütçe tavanı vardır),
  `api-key-permissions.mdx` (izinler; izinlerden önce oluşturulan anahtarlar **tam yetkilidir**).
- **Düzeltme önerisi:**
  1. Üretim için ayrı proje + **proje aylık bütçe tavanı** (ör. beklenen aylık harcamanın 2–3 katı); otomatik ödeme
     kapalı ya da düşük tutarlı.
  2. Sunucu anahtarı yeni oluşturulsun ve yalnız iki izin taşısın: **Temporary API keys** + **Speech-to-text,
     real-time**. Files, async, TTS, cloned voices, usage, model listing kapalı.
  3. İç test için ayrı proje ve ayrı anahtar (E1).
  4. Bakiye/harcama e-posta uyarısı varsa açın; yoksa haftada bir kullanım özetine bakın.

### O4 — Hizmet ucuza durdurulabilir: ücretsiz plan, her istekte Durable Object, atlatılabilen IP sınırı

- **Önem:** Önemli (bakiye zarar görmez; bütün aboneler hizmetsiz kalır).
- **Yer:** `sunucu/src/uygulama.ts:140-146` (IP sayacı, doğrulamadan **önce** ve her istekte),
  `sunucu/src/sayac.ts:142-162`, `sunucu/wrangler.toml:1,8`, `sunucu/README.md:185-189`.
- **Senaryo ve kanıt:**
  1. **Günlük istek kotası:** Kimliksiz biri saniyede ~1,2 istekle ücretsiz planın günlük 100.000 isteğini bitirir;
     UTC gece yarısına dek kimse anahtar alamaz. IP sınırı bunu durdurmaz: 429 dönen istek de sayılır. README bunu
     kabul edilmiş sınır olarak yazıyor; ücretli üründe yayın öncesi yeniden değerlendirilmeli.
  2. **IP sınırı adres başına:** PoC-5: bir adres 20 geçersiz istekte engellendi; aynı /64 içindeki 200 farklı IPv6
     adresinden gelen 200 geçersiz isteğin **hiçbiri** engellenmedi. Her yeni adres yeni bir sayaç nesnesi uyandırır.
  3. **Geçerli istek de IP engeline takılır:** `denetle` imzadan önce çalışır. Aynı operatör NAT adresini paylaşan
     biri dakikada 20 bozuk istekle o adresteki gerçek abonelere sürekli `cok_sik` aldırabilir.
  4. **Durable Object kotaları (kuşku; rakamlar bellekten, Cloudflare belgelerine bu ortamdan ulaşılamadı):** ücretsiz
     planda nesne isteği ve çalışma süresi de günlük sınırlıdır. Her istemci isteği 2–3 nesne çağrısı yapar; olağan
     kullanımda bile ilk dolan kota bu olabilir. Kota dolunca çağrı hata verir ve sunucu 500 döner (kapalı kalır,
     anahtar vermez: kod izi `uygulama.ts:121-132`).
- **Dolar etkisi:** Soniox'a 0 $. Kesinti süresince abonelikler çalışmaz (iade ve yorum riski).
- **Düzeltme önerisi:**
  1. Sırayı değiştirin: önce gövde ve imza (durumsuz; zincir önbellekte ~0 ms), IP sayacına **yalnız geçersiz
     istekte** bakın. Geçerli işlem taşıyan istek IP engeline takılmasın; onu zaten abonelik sayacı sınırlıyor.
  2. IP anahtarını IPv4'te adres, IPv6'da **/64** yapın.
  3. Ucuz ön eleme: gövde üç parçalı JWS değilse ya da `x5c[2]` sabit kökle aynı değilse hiçbir nesne çağrılmadan
     reddedin.
  4. Mağaza yayınından önce Workers ücretli plana geçin ve Cloudflare'de harcama uyarısı kurun. Özel alan adıyla
     Cloudflare hız sınırı kuralı eklenebilir (`workers.dev` adresinde eklenemez).

### O5 — Tek abone Soniox'un eşzamanlılık sınırını doldurabilir; sınır olağan kullanım için de dar

- **Önem:** Önemli (erişilebilirlik; dolar etkisi yok).
- **Yer:** `sunucu/src/sayac.ts:13,77-83` (dakikada 6 istek; eşzamanlılık penceresi yok), `sunucu/README.md:105`.
- **Senaryo:** Soniox'un varsayılan sınırı kuruluş başına **10 eşzamanlı akış**
  (`stt_rt_limits-and-quotas.mdx`). Bir abone dakikada 6 anahtar alır; her akış 120 sn sürer: 12 eşzamanlı akış.
  O sürede diğer abonelerin akışları 429 ile reddedilir. Bedeli kendi kotasıdır: abone başına haftada ~13 dk,
  sandbox kimliği başına günde ~2,5 dk kesinti. Saldırı olmadan da sınır dardır: devir sırasında kullanıcı kısa süre
  iki akış tutar; aynı anda ~8 dinleyiciden sonrası reddedilir.
- **Kanıt:** PoC-4: aynı işlemle 61 saniyede **12** adet 120 sn'lik anahtar verildi.
- **Kuşku (denenmedi):** Belgeye göre bağlantı, ilk akış başlamadan canlı tutulabilir ve bağlantı yuvası sayılır
  (`authentication_websocket-authentication.mdx`, "Connection timeouts"). Geçici anahtarla açılıp akış başlatılmayan
  bağlantılar anahtarın 60 sn'lik ömründen sonra da açık kalıyorsa, bir abone 80 anahtarla bağlantı sınırını uzun
  süre doldurabilir.
- **Düzeltme önerisi:**
  1. Yayından önce Soniox'tan eşzamanlılık artışı isteyin (Console → Limits; 1–3 iş günü).
  2. Abonelik başına eşzamanlılık penceresi ekleyin: son `OTURUM_SANIYE` içinde en çok 3–4 anahtar (olağan kullanım:
     bir etkin akış + bir devir + bir dur-başlat). `ayirmalar` kaydı bunun için zaten var.
  3. Boşta bağlantı davranışını bir deneme anahtarıyla ölçün.

### N1 — Aile Paylaşımı işlemi kabul ediliyor

- **Önem:** Öneri.
- **Yer:** `sunucu/src/abonelik.ts:24-42` (`inAppOwnershipType` okunmuyor).
- **Senaryo:** Ürün bugün paylaşıma kapalı (`scripts/abonelik-kur.py:69`, `Abonelik.storekit`). App Store Connect'te
  bir kez açılırsa geri kapatılamaz; her aile üyesi kendi `originalTransactionId` değeriyle ayrı kota alır: tek
  ödemeyle 6 kota (haftada ~2,9 $ olağan maliyet).
- **Kanıt:** PoC-2: `FAMILY_SHARED` işlem 200 aldı, `kalan_sn = 9480`.
- **Düzeltme önerisi:** `inAppOwnershipType !== 'PURCHASED'` ise `abonelik_yok`.

### N2 — İade edilen aboneliğin eldeki işlemi dönem sonuna dek geçer

- **Önem:** Öneri (README'de bilinen sınır).
- **Yer:** `sunucu/src/abonelik.ts:33`, `sunucu/README.md:181-183`.
- **Senaryo:** Abone kotayı kullanır, iade alır; elindeki eski işlemde `revocationDate` yoktur. Yeniden satın alıp
  yine iade isterse her tur yeni dönem ve yeni kota demektir. Turu Apple'ın iade onayı sınırlar.
- **Dolar etkisi:** Tur başına 0,48 $ (O2 ile en kötü ~3 $); gelir 0.
- **Kanıt:** PoC-8: `revocationDate` taşıyan kopya 403, aynı aboneliğin eski kopyası 200.
- **Düzeltme önerisi:** App Store Server Notifications V2 (`REFUND`, `REVOKE`) ile iade edilen aboneliğin özetini
  sayaçta "kapalı" işaretleyin. Abone sayısı artınca yapılır.

### N3 — Teklif dönemleri tam kota alır; `isUpgraded` okunmuyor

- **Önem:** Öneri (bugün tek ürün, teklif yok).
- **Yer:** `sunucu/src/abonelik.ts:24-42`, `sunucu/README.md:176-178`.
- **Senaryo:** İleride ücretsiz deneme eklenirse her yeni Apple Kimliği ödemeden 160 dk alır. İkinci bir ürün
  eklenirse yükseltilmiş eski işlem süresi dolana dek geçer.
- **Kanıt:** PoC-3: `offerType=1`, `FREE_TRIAL`, `price=0` işlem 200 aldı.
- **Düzeltme önerisi:** Teklif eklenmeden önce `offerDiscountType === 'FREE_TRIAL'` için ayrı, küçük bütçe;
  `isUpgraded === true` ise ret.

### N4 — Geliştirici bölümü mağaza yapısında da açık

- **Önem:** Öneri (bakiye riski yok).
- **Yer:** `CanliCeviri/Arayuz/AyarlarEkrani.swift:331-338`, `Arayuz/TanilamaEkrani.swift:41`,
  `Arayuz/GelistiriciBolumu.swift`, `Bulut/SonioxAnahtarKaynagi.swift:27-32`.
- **Değerlendirme:** Mağaza yapısında sürüm satırına uzun basınca motor seçimi ve Soniox/Alania anahtar alanları
  açılır. Girilen anahtar kullanıcının **kendi** Soniox hesabıdır ve yalnız sabit Soniox adresine gider; abonelik
  kapısı yine geçerlidir (`Durum.swift:324-330`). Proje sahibinin bakiyesine yol açmaz. Risk başka: gizli özellik
  App Review'da ret nedeni olabilir.
- **Düzeltme önerisi:** Bölümü `#if DENEME` içine alın; mağaza yapısında yalnız Tanılama kaydı kalsın.

### N5 — İş akışları: sabitleme, gizli değerlerin kapsamı, yetkiler

- **Önem:** Öneri.
- **Yer ve değerlendirme:**
  - **İyi:** `pull_request` yalnız `canli-ceviri-sunucu.yml`'de ve o iş (`sina`) hiçbir gizli değere dokunmuyor;
    `pull_request_target` yok. Gizli değer kullanan işler yalnız `workflow_dispatch` + varsayılan dal denetimiyle
    çalışıyor. Bu dört iş akışında `${{ inputs.* }}` hiçbir `run:` satırına doğrudan girmiyor (hep `env`).
    `permissions` en az düzeyde.
  - Action'lar etiketle sabit (`actions/checkout@v4`, `setup-node@v4`, `setup-python@v5`, `upload-artifact@v4`),
    SHA ile değil. Hepsi GitHub'ın kendi action'ı; yine de SHA ile sabitleyin.
  - Gizli değerler depo düzeyinde. Yazma yetkisi olan herkes, herhangi bir dalda iş akışı değiştirerek okuyabilir.
    Tek kişilik depoda sorun değil; ortak çalışan eklenirse `SONIOX_API_KEY`, `CLOUDFLARE_API_TOKEN`, `ASC_*`
    değerlerini varsayılan dala kısıtlı, onaylı bir GitHub Environment'a taşıyın.
  - `docs/yayin.md:90`: App Store Connect API anahtarı **Admin**. Yükleme ve abonelik kurulumu için App Manager
    yeter.
  - `CLOUDFLARE_API_TOKEN` Worker'ı yeniden yayımlayabildiği için Soniox anahtarına eşdeğerdir (değiştirilmiş Worker
    anahtarı dışarı gönderebilir). Belirteci yalnız bu hesaba ve Workers düzenlemeye kısıtlayın.
  - `testflight.yml:124`: temizlenmiş anahtar için `echo "::add-mask::$anahtar"` ekleyin. Arşiv kaydı derleyici
    tanılarını 4 satır bağlamla herkese açık kayda basıyor (`:176`); gizli değer boşlukla yapıştırıldıysa GitHub'ın
    maskesi temizlenmiş hâli tanımayabilir. Artefakt için temizlik zaten var (`:250-269`).
  - Artefaktlar (`testflight-kaydi`, derleme kayıtları) herkese açık depoda oturum açmış herkesçe indirilebilir.
    İçlerinde imzalama kimliği adı (gerçek ad) olabilir; kimlikler gizleniyor, ad gizlenmiyor.
  - Kapsam dışı ama aynı gizli değer havuzunu paylaşan iş akışlarında `${{ inputs.* }}` doğrudan `run:` içinde:
    `audio.yml:55`, `moda-radar-veri.yml:58,83-84`, `yatirim-ajani.yml:42`. Yalnız yazma yetkililer tetikleyebilir;
    yine de `env` üzerinden geçirin.

### N6 — Herkese açık deneme .ipa'sı

- **Önem:** Öneri (bakiye riski yok).
- **Yer:** `.github/workflows/canli-ceviri-ipa.yml:49` (`DENEME`), `CanliCeviri/Anahtarlik.swift:95-101`.
- **Değerlendirme:** Bu yapı anahtarsız derleniyor ve `DENEME` olduğu için sunucuyu hiç kullanmıyor; doğrulandı
  (kod izi). Bakiye yolu yok. İki not: (a) abonelik kapısı olmadığı için cihaz motoru herkese ücretsizdir (gelir
  kararı, bilinçli); (b) iş akışı `GomuluAnahtar.swift` dosyasının boş olduğunu denetlemiyor.
- **Düzeltme önerisi:** `.ipa` iş akışına da "dosya depodaki boş hâlinde mi" denetimini ekleyin
  (`testflight.yml:110` ile aynı satır).

### N7 — Belgeler ve beyanlar güncel değil

- **Önem:** Öneri.
- **Yer:** `canli-ceviri/docs/yayin.md:55-58` (eski ürün kimliği `canliceviri.sinirsiz.haftalik`), `:127-130`
  ("Veri Toplanmıyor"), `:133-134` ("günde 10 dakika ücretsiz"), `sunucu/README.md:7-8`.
- **Değerlendirme:** Bulut motoru sesi Soniox'a gönderiyor ve sunucu abonelik işlemini görüyor; App Store gizlilik
  beyanı ve inceleme notu buna göre yeniden yazılmalı (gizlilik sayfası `web/gizlilik.html` güncel). Hukuki görüş
  değildir.

### N8 — Küçük notlar

- **Önem:** Öneri.
- `sunucu/src/uygulama.ts:162,169`: 401 (`imza_gecersiz`) ile 403 (`abonelik_yok`) ayrımı imzanın geçerli olduğunu
  söyler. README'deki "hangi adımda düştüğünü söylemez" cümlesi bu kadarıyla doğru değil; zararı yok.
- `sunucu/src/abonelik.ts:30`: süresi 1 sn sonra dolacak (ya da 59 sn önce dolmuş) işlem tam 120 sn'lik dilim alır
  (PoC-7). En çok ~3 dk; önemsiz.
- `sunucu/src/uygulama.ts:142-148`: IP sayacı istek bitince artar; aynı anda gönderilen N geçersiz isteğin hepsi
  denetimi geçer. Yalnız yük üretir.
- `sunucu/src/sayac.ts`: biten aboneliklerin ve sandbox kimliklerinin kayıtları silinmiyor (README'de yazılı).
  Küçük; ileride `alarm` ile temizlenebilir.
- OCSP/CRL yok: yalnız Apple'ın yaprak ya da ara anahtarı ele geçip iptal edilirse fark eder. Kabul edilebilir.
- İlk zincir doğrulaması yerelde ~4–7 ms sürdü (PoC-6c); ücretsiz planın 10 ms sınırına yakın. O4-4 ile çözülür.

---

## İyi yapılmış ve doğrulanmış

- **Abone olmayan anahtar alamıyor.** İmzasız, başka köke bağlı, başka uygulamaya ait, süresi dolmuş, iade işaretli,
  yanlış ortamlı işlemler reddediliyor (mevcut 71 test + kod izi). Üretim girişi kökü dışarıdan almıyor
  (`index.ts:13-18`); kök bayt bayt sabit ve iş akışı Apple'daki kopyayla karşılaştırıyor.
- **JWS doğrulaması:** `alg` yalnız `ES256`; `none`/`HS256` reddi testli. `x5c` tam üç sertifika; kök eşitliği;
  yayımcı adı + imza zinciri; tarih denetimi önbellekte de yineleniyor; ara ve yaprak OID'leri; yaprak yetkili
  değil; imza tam 64 bayt (ham r‖s). Sertifika sonuna eklenen baytlar reddediliyor ve önbellek bu yolla
  boşaltılamıyor (PoC-6). Apple'ın gerçek ara + yaprak sertifikası sabit kökle doğrulanıyor.
- **Tür karışıklığı yok:** yenileme bilgisi, bildirim ve uygulama işlemi yüklerinde `bundleId` + `productId` + `type`
  + `expiresDate` birlikte bulunmaz; reddedilir (kod izi).
- **Kota yarışta aşılmıyor:** `ayir` eşzamanlı, tek nesnede; eşzamanlı 10 istekte fazla harcama yok (mevcut test).
  Eski `expiresDate` bütçeyi sıfırlayamıyor; Production ve Sandbox sayaçları ayrı; Sandbox'ta dönem oyunu UTC günüyle
  kapatılmış. Paylaşılan JWS kotayı da paylaşır.
- **Süre tutarlılığı:** `single_use` + `expires_in_seconds: 60` + `max_session_duration_seconds = düşülen süre`;
  Soniox tam akış süresini faturalar. Soniox hata verirse yalnız o ayırma geri alınır; anahtar verilmeden kota
  düşmez, kota düşmeden anahtar verilmez. Sayaç hatasında sunucu kapalı kalır (500).
- **Sızıntı yok (sunucu):** yanıt ve kayıtlarda Soniox anahtarı, JWS, abonelik kimliği, IP yok; kayıt yalnız sonuç
  kodu, ortam, 24 karakterlik tuzlu özet. `client_reference_id` HMAC-SHA-256; tuz yoksa sunucu çalışmıyor.
- **Sızıntı yok (uygulama):** geçici anahtar yalnız bellekte ve yalnız `Authorization` başlığında; JWS yalnız istek
  gövdesinde, yalnız sabit `https` adrese. Tanılama yalnız kod, süre ve kelime sayısı yazar; konuşma/çeviri metni,
  anahtar, işlem yazılmaz. `UserDefaults`'ta yalnız kalan kota, dönem bitişi ve ayarlar; kullanıcı anahtarları
  Anahtar Zinciri'nde (`AfterFirstUnlockThisDeviceOnly`). ATS istisnası yok; oturumlar `ephemeral`.
- **Yerel abonelik kapısı atlanırsa kazanç yok:** mağaza yapısında uzun ömürlü anahtar yok; sunucu işlem olmadan
  anahtar vermez. Atlayan yalnız cihaz motorunu (Apple, maliyetsiz) kullanır.
- **İş akışları:** çatal PR'ları gizli değere erişemiyor; girdiler `env` üzerinden; gizli değerler `wrangler`'a
  standart girdiden veriliyor; `.p8` dosyası 600 izinle yazılıp siliniyor. `abonelik-kur.py` belirteci ve anahtarı
  çıktıda gizliyor, hata iletisinde yalnız tür adı yazıyor; aile paylaşımı kapalı, teklif yok.
- Çalışma kopyasında gizli değer, `.dev.vars`, `.p8` ya da anahtar biçimli dizge yok (desen taraması).

## İncelenemeyen ve denenmeyenler

- **Canlı sunucu:** bu ortamın ağ vekili `canli-ceviri-anahtar.fatihbilaly.workers.dev` adresine izin vermedi
  (403); canlı davranış doğrulanmadı. Yayındaki gizli değerlerin ve `wrangler.toml` değerlerinin depodakiyle aynı
  olduğu görülemedi.
- **Gerçek Apple işlemi:** uçtan uca gerçek JWS (Production ya da Sandbox) ile deneme yapılmadı; yalnız gerçek
  sertifika zinciri sınandı. `originalTransactionId`'nin iade + yeniden alımda aynı kaldığı varsayımdır.
- **Soniox davranışları:** `context` faturalaması, boşta bağlantı yuvaları, gerçek zamandan hızlı ses gönderimi,
  geçici anahtarın en küçük/büyük değerleri canlıda ölçülmedi. Soniox konsolundaki izinler, bütçe tavanı ve
  otomatik ödeme görülemedi.
- **Cloudflare ücretsiz plan rakamları** (Durable Object istek, süre, yazma kotaları) belgeden doğrulanamadı.
- **Jailbreak/yan yükleme ile sandbox işlemi** üretme yolu denenmedi (O1 kuşkusu).
- **GitHub ayarları:** dal koruması, gizli değerlerin kapsamı, Actions'ın çatal PR onay ayarı, belirteç yetkileri
  görülemedi. **Git geçmişi** taranmadı (git kullanılmadı): geçmişte gömülmüş bir anahtar varsa bu inceleme görmez.
- **Derlenmiş dosyalar:** TestFlight yapısı ve yayımlanan `.ipa` açılıp içinde anahtar aranmadı.
  `testFlightInternalTestingOnly` önerisi derlenip denenmedi.
- **Satır satır okunmayanlar:** `Hat.swift`, `SonioxCozucu.swift`, arayüz dosyaları ve `abonelik-kur.py`'nin
  tamamı. Bunlarda yalnız anahtar kullanımı, kayıt satırları ve gizli değer işleme yolları izlendi. `web/` klasörü
  yalnız Soniox/sunucu kullanımı açısından tarandı (kullanmıyor).
