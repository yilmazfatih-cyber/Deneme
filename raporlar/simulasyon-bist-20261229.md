# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-29

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,116,665 (+11.7%) | 930,580 (-6.9%) | **977,342 (-2.3%)** | -28.2% | 3,067 |
| gece | 505,735 (-49.4%) | 853,128 (-14.7%) | **704,605 (-29.5%)** | -34.5% | 801,102 |
| gunduz | 89,188 (-91.1%) | 558,571 (-44.1%) | **252,898 (-74.7%)** | -74.7% | 481,878 |
| gece_momentum | 629,343 (-37.1%) | 915,241 (-8.5%) | **845,942 (-15.4%)** | -23.8% | 849,785 |
| trend_50 | 933,759 (-6.6%) | 824,660 (-17.5%) | **1,005,136 (+0.5%)** | -31.7% | 154,167 |
| haftalik_momentum | 925,595 (-7.4%) | 819,065 (-18.1%) | **933,948 (-6.6%)** | -34.6% | 126,593 |
| model ridge eşik 0.00% | 1,165,728 (+16.6%) | 1,002,675 (+0.3%) | **735,815 (-26.4%)** | -39.3% | 183,325 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 365,050 (-63.5%) | 659,326 (-34.1%) | **482,057 (-51.8%)** | -58.4% | 635,179 |
| model mlp eşik 0.25% | 538,649 (-46.1%) | 601,296 (-39.9%) | **423,369 (-57.7%)** | -58.8% | 486,595 |
| model mlp eşik 0.50% | 1,287,780 (+28.8%) | 839,566 (-16.0%) | **954,789 (-4.5%)** | -38.8% | 539,030 |
| model mlp eşik 0.75% | 1,165,372 (+16.5%) | 929,747 (-7.0%) | **751,148 (-24.9%)** | -37.1% | 225,177 |
| model mlp eşik 1.00% | 1,173,088 (+17.3%) | 905,971 (-9.4%) | **925,153 (-7.5%)** | -27.6% | 132,748 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **735,815 (-26.4%)**, maks düşüş -39.3%, maliyet 183,325. Dışarı korelasyon 0.039.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
