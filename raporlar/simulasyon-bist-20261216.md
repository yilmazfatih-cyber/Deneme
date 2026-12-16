# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-16

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,123,966 (+12.4%) | 938,930 (-6.1%) | **983,732 (-1.6%)** | -28.2% | 3,076 |
| gece | 509,064 (-49.1%) | 862,947 (-13.7%) | **709,243 (-29.1%)** | -33.8% | 781,951 |
| gunduz | 94,143 (-90.6%) | 560,527 (-43.9%) | **266,949 (-73.3%)** | -73.6% | 474,889 |
| gece_momentum | 632,658 (-36.7%) | 920,050 (-8.0%) | **850,399 (-15.0%)** | -22.7% | 826,598 |
| trend_50 | 930,308 (-7.0%) | 826,440 (-17.4%) | **1,001,420 (+0.1%)** | -31.7% | 150,328 |
| haftalik_momentum | 932,240 (-6.8%) | 825,436 (-17.5%) | **940,652 (-5.9%)** | -34.7% | 124,636 |
| model ridge eşik 0.00% | 1,175,297 (+17.5%) | 987,028 (-1.3%) | **741,855 (-25.8%)** | -39.2% | 181,212 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 371,017 (-62.9%) | 678,224 (-32.2%) | **489,937 (-51.0%)** | -58.1% | 625,764 |
| model mlp eşik 0.25% | 582,336 (-41.8%) | 623,578 (-37.6%) | **457,707 (-54.2%)** | -55.1% | 476,887 |
| model mlp eşik 0.50% | 1,427,370 (+42.7%) | 850,953 (-14.9%) | **1,058,284 (+5.8%)** | -30.0% | 523,431 |
| model mlp eşik 0.75% | 1,185,475 (+18.5%) | 942,926 (-5.7%) | **764,105 (-23.6%)** | -37.2% | 218,214 |
| model mlp eşik 1.00% | 1,192,260 (+19.2%) | 918,963 (-8.1%) | **940,273 (-6.0%)** | -27.6% | 127,180 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **741,855 (-25.8%)**, maks düşüş -39.2%, maliyet 181,212. Dışarı korelasyon 0.035.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
