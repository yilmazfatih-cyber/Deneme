# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-11

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,100,574 (+10.1%) | 950,897 (-4.9%) | **963,259 (-3.7%)** | -28.2% | 3,046 |
| gece | 506,436 (-49.4%) | 869,293 (-13.1%) | **705,581 (-29.4%)** | -33.7% | 775,561 |
| gunduz | 94,340 (-90.6%) | 566,921 (-43.3%) | **267,506 (-73.2%)** | -73.6% | 472,499 |
| gece_momentum | 634,168 (-36.6%) | 930,967 (-6.9%) | **852,428 (-14.8%)** | -22.4% | 819,167 |
| trend_50 | 906,032 (-9.4%) | 846,503 (-15.3%) | **975,289 (-2.5%)** | -31.7% | 148,443 |
| haftalik_momentum | 908,815 (-9.1%) | 838,230 (-16.2%) | **917,016 (-8.3%)** | -34.6% | 123,225 |
| model ridge eşik 0.00% | 1,169,935 (+17.0%) | 1,002,675 (+0.3%) | **738,471 (-26.2%)** | -39.3% | 176,732 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 356,976 (-64.3%) | 689,638 (-31.0%) | **471,395 (-52.9%)** | -58.4% | 621,421 |
| model mlp eşik 0.25% | 583,522 (-41.6%) | 636,887 (-36.3%) | **458,639 (-54.1%)** | -54.6% | 472,479 |
| model mlp eşik 0.50% | 1,403,663 (+40.4%) | 868,813 (-13.1%) | **1,040,707 (+4.1%)** | -29.4% | 514,820 |
| model mlp eşik 0.75% | 1,164,681 (+16.5%) | 950,893 (-4.9%) | **750,702 (-24.9%)** | -37.1% | 216,085 |
| model mlp eşik 1.00% | 1,192,260 (+19.2%) | 918,963 (-8.1%) | **940,273 (-6.0%)** | -27.6% | 127,180 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **738,471 (-26.2%)**, maks düşüş -39.3%, maliyet 176,732. Dışarı korelasyon 0.035.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
