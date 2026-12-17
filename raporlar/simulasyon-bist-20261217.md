# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-17

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,110,239 (+11.0%) | 938,930 (-6.1%) | **971,718 (-2.8%)** | -28.2% | 3,058 |
| gece | 511,233 (-48.9%) | 862,947 (-13.7%) | **712,265 (-28.8%)** | -33.8% | 784,139 |
| gunduz | 92,038 (-90.8%) | 560,527 (-43.9%) | **260,979 (-73.9%)** | -73.9% | 475,682 |
| gece_momentum | 636,349 (-36.4%) | 920,050 (-8.0%) | **855,359 (-14.5%)** | -22.7% | 829,159 |
| trend_50 | 922,599 (-7.7%) | 826,440 (-17.4%) | **993,122 (-0.7%)** | -31.7% | 150,645 |
| haftalik_momentum | 924,107 (-7.6%) | 825,436 (-17.5%) | **932,447 (-6.8%)** | -34.7% | 124,624 |
| model ridge eşik 0.00% | 1,149,655 (+15.0%) | 987,028 (-1.3%) | **725,670 (-27.4%)** | -39.2% | 181,188 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 362,673 (-63.7%) | 678,224 (-32.2%) | **478,918 (-52.1%)** | -58.1% | 627,190 |
| model mlp eşik 0.25% | 563,633 (-43.6%) | 623,578 (-37.6%) | **443,006 (-55.7%)** | -56.1% | 478,201 |
| model mlp eşik 0.50% | 1,379,225 (+37.9%) | 850,953 (-14.9%) | **1,022,588 (+2.3%)** | -30.7% | 523,378 |
| model mlp eşik 0.75% | 1,185,475 (+18.5%) | 942,926 (-5.7%) | **764,105 (-23.6%)** | -37.2% | 218,214 |
| model mlp eşik 1.00% | 1,192,260 (+19.2%) | 918,963 (-8.1%) | **940,273 (-6.0%)** | -27.6% | 127,180 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **725,670 (-27.4%)**, maks düşüş -39.2%, maliyet 181,188. Dışarı korelasyon 0.033.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
