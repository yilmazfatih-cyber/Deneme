# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-24

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,115,916 (+11.6%) | 930,441 (-7.0%) | **976,687 (-2.3%)** | -28.2% | 3,066 |
| gece | 510,752 (-48.9%) | 853,328 (-14.7%) | **711,594 (-28.8%)** | -33.9% | 794,780 |
| gunduz | 89,857 (-91.0%) | 558,357 (-44.2%) | **254,795 (-74.5%)** | -74.5% | 479,584 |
| gece_momentum | 633,342 (-36.7%) | 915,166 (-8.5%) | **851,318 (-14.9%)** | -23.3% | 841,896 |
| trend_50 | 932,267 (-6.8%) | 824,627 (-17.5%) | **1,003,529 (+0.4%)** | -31.7% | 152,865 |
| haftalik_momentum | 921,267 (-7.9%) | 818,921 (-18.1%) | **929,581 (-7.0%)** | -34.7% | 126,021 |
| model ridge eşik 0.00% | 1,149,655 (+15.0%) | 987,028 (-1.3%) | **725,670 (-27.4%)** | -39.2% | 181,188 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 364,638 (-63.5%) | 662,402 (-33.8%) | **481,512 (-51.8%)** | -58.1% | 633,483 |
| model mlp eşik 0.25% | 541,703 (-45.8%) | 601,345 (-39.9%) | **425,770 (-57.4%)** | -58.9% | 484,322 |
| model mlp eşik 0.50% | 1,292,730 (+29.3%) | 838,920 (-16.1%) | **958,459 (-4.2%)** | -39.0% | 532,419 |
| model mlp eşik 0.75% | 1,159,474 (+15.9%) | 929,594 (-7.0%) | **747,346 (-25.3%)** | -37.2% | 222,774 |
| model mlp eşik 1.00% | 1,168,874 (+16.9%) | 905,971 (-9.4%) | **921,830 (-7.8%)** | -27.6% | 129,976 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **725,670 (-27.4%)**, maks düşüş -39.2%, maliyet 181,188. Dışarı korelasyon 0.036.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
