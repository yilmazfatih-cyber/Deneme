# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-15

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,113,986 (+11.4%) | 938,930 (-6.1%) | **974,997 (-2.5%)** | -28.2% | 3,063 |
| gece | 510,982 (-48.9%) | 862,947 (-13.7%) | **711,915 (-28.8%)** | -33.8% | 779,872 |
| gunduz | 93,510 (-90.6%) | 560,527 (-43.9%) | **265,153 (-73.5%)** | -73.6% | 474,090 |
| gece_momentum | 632,905 (-36.7%) | 920,050 (-8.0%) | **850,729 (-14.9%)** | -22.6% | 824,045 |
| trend_50 | 908,920 (-9.1%) | 826,440 (-17.4%) | **978,397 (-2.2%)** | -31.7% | 149,993 |
| haftalik_momentum | 915,558 (-8.4%) | 825,436 (-17.5%) | **923,820 (-7.6%)** | -34.7% | 123,778 |
| model ridge eşik 0.00% | 1,169,943 (+17.0%) | 987,028 (-1.3%) | **738,476 (-26.2%)** | -39.2% | 178,990 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 369,312 (-63.1%) | 678,224 (-32.2%) | **487,684 (-51.2%)** | -58.1% | 624,576 |
| model mlp eşik 0.25% | 576,563 (-42.3%) | 623,578 (-37.6%) | **453,170 (-54.7%)** | -55.1% | 475,503 |
| model mlp eşik 0.50% | 1,389,808 (+39.0%) | 850,953 (-14.9%) | **1,030,435 (+3.0%)** | -30.0% | 520,224 |
| model mlp eşik 0.75% | 1,153,411 (+15.3%) | 942,926 (-5.7%) | **743,438 (-25.7%)** | -37.2% | 218,183 |
| model mlp eşik 1.00% | 1,192,260 (+19.2%) | 918,963 (-8.1%) | **940,273 (-6.0%)** | -27.6% | 127,180 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **738,476 (-26.2%)**, maks düşüş -39.2%, maliyet 178,990. Dışarı korelasyon 0.036.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
