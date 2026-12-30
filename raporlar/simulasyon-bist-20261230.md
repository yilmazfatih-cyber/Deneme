# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-30

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,146,982 (+14.7%) | 930,441 (-7.0%) | **1,003,877 (+0.4%)** | -28.2% | 3,107 |
| gece | 506,101 (-49.4%) | 853,328 (-14.7%) | **705,114 (-29.5%)** | -34.5% | 803,246 |
| gunduz | 90,995 (-90.9%) | 558,357 (-44.2%) | **258,022 (-74.2%)** | -74.7% | 482,633 |
| gece_momentum | 628,124 (-37.2%) | 915,166 (-8.5%) | **844,303 (-15.6%)** | -23.9% | 852,040 |
| trend_50 | 958,365 (-4.2%) | 824,627 (-17.5%) | **1,031,622 (+3.2%)** | -31.7% | 155,154 |
| haftalik_momentum | 949,811 (-5.0%) | 818,921 (-18.1%) | **958,382 (-4.2%)** | -34.7% | 126,902 |
| model ridge eşik 0.00% | 1,181,925 (+18.2%) | 987,028 (-1.3%) | **746,039 (-25.4%)** | -39.2% | 185,598 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 378,340 (-62.2%) | 662,402 (-33.8%) | **499,607 (-50.0%)** | -58.1% | 637,602 |
| model mlp eşik 0.25% | 547,857 (-45.2%) | 601,345 (-39.9%) | **430,607 (-56.9%)** | -58.9% | 487,960 |
| model mlp eşik 0.50% | 1,298,972 (+29.9%) | 838,920 (-16.1%) | **963,087 (-3.7%)** | -39.0% | 541,051 |
| model mlp eşik 0.75% | 1,179,816 (+18.0%) | 929,594 (-7.0%) | **760,457 (-24.0%)** | -37.2% | 225,037 |
| model mlp eşik 1.00% | 1,189,381 (+18.9%) | 905,971 (-9.4%) | **938,002 (-6.2%)** | -27.6% | 132,767 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **746,039 (-25.4%)**, maks düşüş -39.2%, maliyet 185,598. Dışarı korelasyon 0.039.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
