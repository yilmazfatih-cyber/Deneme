# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-22

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,118,732 (+11.9%) | 930,580 (-6.9%) | **979,152 (-2.1%)** | -28.2% | 3,070 |
| gece | 505,621 (-49.4%) | 853,128 (-14.7%) | **704,447 (-29.6%)** | -33.8% | 790,510 |
| gunduz | 92,097 (-90.8%) | 558,571 (-44.1%) | **261,147 (-73.9%)** | -73.9% | 478,051 |
| gece_momentum | 628,806 (-37.1%) | 915,241 (-8.5%) | **845,220 (-15.5%)** | -23.1% | 837,088 |
| trend_50 | 933,677 (-6.6%) | 824,660 (-17.5%) | **1,005,047 (+0.5%)** | -31.7% | 152,075 |
| haftalik_momentum | 924,077 (-7.6%) | 819,065 (-18.1%) | **932,416 (-6.8%)** | -34.6% | 125,195 |
| model ridge eşik 0.00% | 1,149,648 (+15.0%) | 1,002,675 (+0.3%) | **725,666 (-27.4%)** | -39.3% | 178,930 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 357,647 (-64.2%) | 659,326 (-34.1%) | **472,281 (-52.8%)** | -58.4% | 629,767 |
| model mlp eşik 0.25% | 544,786 (-45.5%) | 601,296 (-39.9%) | **428,193 (-57.2%)** | -57.6% | 481,945 |
| model mlp eşik 0.50% | 1,353,091 (+35.3%) | 839,566 (-16.0%) | **1,003,212 (+0.3%)** | -32.0% | 530,348 |
| model mlp eşik 0.75% | 1,161,186 (+16.1%) | 929,747 (-7.0%) | **748,449 (-25.2%)** | -37.1% | 222,926 |
| model mlp eşik 1.00% | 1,168,874 (+16.9%) | 905,971 (-9.4%) | **921,830 (-7.8%)** | -27.6% | 129,976 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **725,666 (-27.4%)**, maks düşüş -39.3%, maliyet 178,930. Dışarı korelasyon 0.036.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
