# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-11

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,101,388 (+10.1%) | 950,790 (-4.9%) | **963,972 (-3.6%)** | -28.2% | 3,047 |
| gece | 506,829 (-49.3%) | 869,527 (-13.0%) | **706,129 (-29.4%)** | -33.7% | 775,536 |
| gunduz | 94,343 (-90.6%) | 566,703 (-43.3%) | **267,517 (-73.2%)** | -73.6% | 472,486 |
| gece_momentum | 633,756 (-36.6%) | 930,891 (-6.9%) | **851,874 (-14.8%)** | -22.5% | 818,905 |
| trend_50 | 905,973 (-9.4%) | 846,469 (-15.4%) | **975,226 (-2.5%)** | -31.7% | 148,438 |
| haftalik_momentum | 908,665 (-9.1%) | 838,083 (-16.2%) | **916,865 (-8.3%)** | -34.7% | 123,217 |
| model ridge eşik 0.00% | 1,170,956 (+17.1%) | 1,002,675 (+0.3%) | **739,115 (-26.1%)** | -39.2% | 176,772 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 359,254 (-64.1%) | 690,136 (-31.0%) | **474,403 (-52.6%)** | -58.1% | 622,492 |
| model mlp eşik 0.25% | 581,850 (-41.8%) | 636,940 (-36.3%) | **457,325 (-54.3%)** | -54.8% | 472,760 |
| model mlp eşik 0.50% | 1,399,393 (+39.9%) | 868,144 (-13.2%) | **1,037,541 (+3.8%)** | -29.7% | 513,998 |
| model mlp eşik 0.75% | 1,162,964 (+16.3%) | 950,735 (-4.9%) | **749,595 (-25.0%)** | -37.2% | 215,942 |
| model mlp eşik 1.00% | 1,192,260 (+19.2%) | 918,963 (-8.1%) | **940,273 (-6.0%)** | -27.6% | 127,180 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **739,115 (-26.1%)**, maks düşüş -39.2%, maliyet 176,772. Dışarı korelasyon 0.035.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
