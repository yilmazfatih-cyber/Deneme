# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-28

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,099,332 (+9.9%) | 930,580 (-6.9%) | **962,172 (-3.8%)** | -28.2% | 3,044 |
| gece | 501,559 (-49.8%) | 853,128 (-14.7%) | **698,786 (-30.1%)** | -34.4% | 798,996 |
| gunduz | 89,068 (-91.1%) | 558,571 (-44.1%) | **252,557 (-74.7%)** | -74.7% | 481,119 |
| gece_momentum | 623,609 (-37.6%) | 915,241 (-8.5%) | **838,234 (-16.2%)** | -23.7% | 847,257 |
| trend_50 | 917,456 (-8.3%) | 824,660 (-17.5%) | **987,586 (-1.2%)** | -31.7% | 153,596 |
| haftalik_momentum | 907,978 (-9.2%) | 819,065 (-18.1%) | **916,171 (-8.4%)** | -34.6% | 126,566 |
| model ridge eşik 0.00% | 1,161,540 (+16.2%) | 1,002,675 (+0.3%) | **733,172 (-26.7%)** | -39.3% | 181,120 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 362,109 (-63.8%) | 659,326 (-34.1%) | **478,173 (-52.2%)** | -58.4% | 633,738 |
| model mlp eşik 0.25% | 533,890 (-46.6%) | 601,296 (-39.9%) | **419,629 (-58.0%)** | -58.8% | 485,329 |
| model mlp eşik 0.50% | 1,283,154 (+28.3%) | 839,566 (-16.0%) | **951,359 (-4.9%)** | -38.8% | 536,169 |
| model mlp eşik 0.75% | 1,161,186 (+16.1%) | 929,747 (-7.0%) | **748,449 (-25.2%)** | -37.1% | 222,926 |
| model mlp eşik 1.00% | 1,168,874 (+16.9%) | 905,971 (-9.4%) | **921,830 (-7.8%)** | -27.6% | 129,976 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **733,172 (-26.7%)**, maks düşüş -39.3%, maliyet 181,120. Dışarı korelasyon 0.037.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
