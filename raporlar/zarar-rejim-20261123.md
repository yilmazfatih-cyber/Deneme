# Zararın kaynağı ve piyasa rejimi — 23 Kasım 2026

Sanal hesap. Yatırım tavsiyesi değildir.

## 1. Zarar nereden geldi (9–20 Kasım, −20.682 TL, −%2,07)

| Hisse | Tutar | Getiri | Beta | Piyasa payı | Hisseye özgü |
|---|---:|---:|---:|---:|---:|
| KCHOL | 98.701 | −%9,1 | 0,97 | −4.381 | −4.565 |
| AHGAZ | 91.845 | −%7,0 | 0,37 | −1.693 | −4.742 |
| TUPRS | 91.664 | −%4,1 | 0,44 | −2.049 | −1.691 |
| BIMAS | 99.050 | −%1,4 | 0,83 | −3.750 | +2.379 |
| Komisyon | | | | | −191 |
| **Toplam** | 381.260 | | | **−11.873** | **−8.619** |

- Zararın %57'si piyasadan: XU100 aynı dönemde −%5,0. Biz alırken piyasa zaten Mayıs'tan beri ayıdaydı.
- %42'si seçimden: KCHOL ve AHGAZ endeksten kötü, BIMAS iyi.
- Görünmeyen maliyet: 618 bin TL nakit faiz almadı (yıllık %40 varsayımıyla ≈ 6.300 TL).
- Yine de endeksin önündeyiz: hesap −%2,1, XU100 −%5,0 (nakdin %62 olması korudu).

## 2. Piyasa rejimi (nicel ajan `rejim` komutu)

- Klasik tanım (zirveden −%20 ayı): **ayı**, 12 Mayıs 2026'dan beri 133 işlem günü. TL bazında zirveden −%27, dolar bazında −%34.
- Geçmiş 10 TL ayısının medyanı 71 gün. Bu kadar uzayan 3 ayının 2'si sonraki 60 günde bitti (n çok küçük; aralık %27–%98).
- Haftalık gizli Markov modeli: ayı olasılığı %68 (TL), %12 (dolar).
- Bugünkü durum kovası (200 gün ortalaması altında, 60 gün momentum eksi, oynaklık yüksek): 20 gün sonra eksi olma %45 (aralık %28–%60); taban oran %42.

## 3. Sınama sonucu (dürüst kısım)

- 2014'ten bu yana ileri yürüyen sınama: model "ayı" dediğinde 4 hafta sonra eksi olma %41, "boğa" dediğinde %40. Fark yok.
- "Ayıda nakde geç" kuralı yıllık %16, endeks %25; düşüşü de azaltmadı.
- Rejim etiketi gelecek oynaklığı da öngörmüyor (korelasyon 0,02).
- Sonuç: rejim bugünü tarif ediyor, yarını tahmin etmiyor. Alım/satım kararı rejime bağlanmayacak; rapora bilgi olarak girecek.

## 4. Bulunan veri hatası

İş Yatırım endeks geçmişi (`endeks_gunluk`) bir gün erken tarihliydi (İstanbul gece yarısı UTC okunuyordu).
Düzeltildi (`isy_ms_tarih`), mevcut dosya +1 gün kaydırıldı; Yahoo ile birebir örtüşüyor. Yalnız aylık sektör
mevsimselliği bu dosyayı kullanıyordu; öncü-takipçi analizi Yahoo serileriyle yapılmıştı, etkilenmedi.
TEFAS tarih dönüşümü de aynı işleve bağlandı.
