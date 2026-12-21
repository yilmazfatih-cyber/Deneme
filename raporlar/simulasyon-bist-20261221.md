# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-21

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,128,921 (+12.9%) | 938,930 (-6.1%) | **988,070 (-1.2%)** | -28.2% | 3,083 |
| gece | 511,282 (-48.9%) | 862,947 (-13.7%) | **712,333 (-28.8%)** | -33.8% | 788,412 |
| gunduz | 92,460 (-90.8%) | 560,527 (-43.9%) | **262,177 (-73.8%)** | -73.9% | 477,253 |
| gece_momentum | 631,751 (-36.8%) | 920,050 (-8.0%) | **849,178 (-15.1%)** | -22.7% | 834,272 |
| trend_50 | 935,390 (-6.5%) | 826,440 (-17.4%) | **1,006,890 (+0.7%)** | -31.7% | 151,567 |
| haftalik_momentum | 930,387 (-7.0%) | 825,436 (-17.5%) | **938,783 (-6.1%)** | -34.7% | 125,196 |
| model ridge eşik 0.00% | 1,149,655 (+15.0%) | 987,028 (-1.3%) | **725,670 (-27.4%)** | -39.2% | 181,188 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 368,765 (-63.1%) | 678,224 (-32.2%) | **486,962 (-51.3%)** | -58.1% | 629,630 |
| model mlp eşik 0.25% | 561,619 (-43.8%) | 623,578 (-37.6%) | **441,424 (-55.9%)** | -56.3% | 480,885 |
| model mlp eşik 0.50% | 1,364,217 (+36.4%) | 850,953 (-14.9%) | **1,011,461 (+1.1%)** | -31.3% | 529,496 |
| model mlp eşik 0.75% | 1,172,576 (+17.3%) | 942,926 (-5.7%) | **755,790 (-24.4%)** | -37.2% | 222,786 |
| model mlp eşik 1.00% | 1,182,082 (+18.2%) | 918,963 (-8.1%) | **932,246 (-6.8%)** | -27.6% | 129,991 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **725,670 (-27.4%)**, maks düşüş -39.2%, maliyet 181,188. Dışarı korelasyon 0.034.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
