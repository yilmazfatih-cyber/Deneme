# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-03

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,160,193 (+16.0%) | 969,329 (-3.1%) | **1,015,440 (+1.5%)** | -26.8% | 3,124 |
| gece | 535,230 (-46.5%) | 881,849 (-11.8%) | **745,698 (-25.4%)** | -30.2% | 762,516 |
| gunduz | 97,552 (-90.2%) | 576,564 (-42.3%) | **276,614 (-72.3%)** | -72.6% | 467,653 |
| gece_momentum | 658,704 (-34.1%) | 942,200 (-5.8%) | **885,409 (-11.5%)** | -20.4% | 803,213 |
| trend_50 | 923,146 (-7.7%) | 857,516 (-14.2%) | **993,712 (-0.6%)** | -30.5% | 144,327 |
| haftalik_momentum | 922,273 (-7.8%) | 844,630 (-15.5%) | **930,595 (-6.9%)** | -33.2% | 120,221 |
| model ridge eşik 0.00% | 1,225,214 (+22.5%) | 1,049,136 (+4.9%) | **773,363 (-22.7%)** | -39.2% | 176,823 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 375,302 (-62.5%) | 715,260 (-28.5%) | **495,594 (-50.4%)** | -56.1% | 615,668 |
| model mlp eşik 0.25% | 619,699 (-38.0%) | 663,351 (-33.7%) | **487,073 (-51.3%)** | -52.2% | 467,436 |
| model mlp eşik 0.50% | 1,445,535 (+44.6%) | 883,307 (-11.7%) | **1,071,752 (+7.2%)** | -29.5% | 504,441 |
| model mlp eşik 0.75% | 1,177,065 (+17.7%) | 950,735 (-4.9%) | **758,684 (-24.1%)** | -37.2% | 213,678 |
| model mlp eşik 1.00% | 1,192,260 (+19.2%) | 918,963 (-8.1%) | **940,273 (-6.0%)** | -27.6% | 127,180 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **773,363 (-22.7%)**, maks düşüş -39.2%, maliyet 176,823. Dışarı korelasyon 0.037.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
