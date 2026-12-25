# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-25

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,112,603 (+11.3%) | 930,580 (-6.9%) | **973,787 (-2.6%)** | -28.2% | 3,061 |
| gece | 508,499 (-49.2%) | 853,128 (-14.7%) | **708,455 (-29.2%)** | -33.9% | 796,883 |
| gunduz | 89,448 (-91.1%) | 558,571 (-44.1%) | **253,636 (-74.6%)** | -74.6% | 480,360 |
| gece_momentum | 631,243 (-36.9%) | 915,241 (-8.5%) | **848,496 (-15.2%)** | -23.2% | 844,725 |
| trend_50 | 925,651 (-7.4%) | 824,660 (-17.5%) | **996,407 (-0.4%)** | -31.7% | 153,359 |
| haftalik_momentum | 914,920 (-8.5%) | 819,065 (-18.1%) | **923,177 (-7.7%)** | -34.6% | 126,300 |
| model ridge eşik 0.00% | 1,148,526 (+14.9%) | 1,002,675 (+0.3%) | **724,957 (-27.5%)** | -39.3% | 181,107 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 360,630 (-63.9%) | 659,326 (-34.1%) | **476,220 (-52.4%)** | -58.4% | 633,735 |
| model mlp eşik 0.25% | 533,773 (-46.6%) | 601,296 (-39.9%) | **419,537 (-58.0%)** | -58.8% | 485,329 |
| model mlp eşik 0.50% | 1,287,008 (+28.7%) | 839,566 (-16.0%) | **954,216 (-4.6%)** | -38.8% | 536,173 |
| model mlp eşik 0.75% | 1,161,186 (+16.1%) | 929,747 (-7.0%) | **748,449 (-25.2%)** | -37.1% | 222,926 |
| model mlp eşik 1.00% | 1,168,874 (+16.9%) | 905,971 (-9.4%) | **921,830 (-7.8%)** | -27.6% | 129,976 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **724,957 (-27.5%)**, maks düşüş -39.3%, maliyet 181,107. Dışarı korelasyon 0.037.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
