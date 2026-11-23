# 23 Kasım 2026 — gün sonu

Sanal hesap. Yatırım tavsiyesi değildir. Midas fiyatı farklı olabilir.

**Hesap:** 980.666 TL (başlangıca göre −%1,93). XU100 aynı dönem −%5,17 (11.710 → 11.105).

**Bugün dolanlar:**
- SAT KCHOL 481 × 188,81 (zarar-kes, 10:00) · SAT AHGAZ 1.950 × 43,88 (zarar-kes, 10:00)
- AL (küçük hisse kolu, 17:30 saatlik çubuğu): BAHKM 132 × 172,50 · RYGYO 540 × 45,66 · AKSGY 2.890 × 8,39 ·
  KLSYN 1.775 × 13,61 · INVES 35 × 675,00 · GMTAS 559 × 43,16 (toplam ≈ 148 bin TL)
- İptal: #12 OZYSR — saatlik veri yok, dolum belirlenemedi; yeniden yazılmadı.

**Yöntem notu:** Küçük hisselerin 5 dakikalık verisi yok; dolum tüm BIST saatlik verisiyle (pencereye düşen tek çubuk 17:30) yapıldı.
`defter-isle` saat dilimi hatası bulundu ve düzeltildi: konteyner UTC iken 20:30 TRT 17:30 okunuyor, 17:00-17:50 alımları aynı akşam işlenmiyordu.
`emir_ver`de aynı hata başlamış pencereye emir yazmaya izin verebiliyordu.

**Yarın emir yok.** Kural eşikleri (kapanış → stop / kâr-al):

| Hisse | Kapanış | Stop | Kâr-al |
|---|---:|---:|---:|
| TUPRS | 324,50 | 313,41 (−%7) | 363,96 |
| BIMAS | 371,00 | 352,94 (−%7) | 409,86 |
| BAHKM | 178,70 | 151,80 (−%12) | 186,30 |
| RYGYO | 45,38 | 40,18 | 49,31 |
| AKSGY | 8,38 | 7,38 | 9,06 |
| KLSYN | 13,63 | 11,98 | 14,70 |
| INVES | 680,00 | 594,00 | 729,00 |
| GMTAS | 43,08 | 37,98 | 46,61 |

**KAP:** Web aramasında portföy hisseleri için bugün önemli bildirim bulunamadı; bot çalıştırılmadı. Hisse dosyası (dosya-kur) bu akşam güncellenmedi.
