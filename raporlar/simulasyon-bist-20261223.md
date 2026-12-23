# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-23

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,106,557 (+10.7%) | 930,580 (-6.9%) | **968,496 (-3.2%)** | -28.2% | 3,054 |
| gece | 505,736 (-49.4%) | 853,128 (-14.7%) | **704,606 (-29.5%)** | -33.9% | 792,625 |
| gunduz | 90,529 (-90.9%) | 558,571 (-44.1%) | **256,701 (-74.3%)** | -74.3% | 478,829 |
| gece_momentum | 628,594 (-37.1%) | 915,241 (-8.5%) | **844,935 (-15.5%)** | -23.2% | 839,626 |
| trend_50 | 928,742 (-7.1%) | 824,660 (-17.5%) | **999,735 (-0.0%)** | -31.7% | 152,566 |
| haftalik_momentum | 918,892 (-8.1%) | 819,065 (-18.1%) | **927,184 (-7.3%)** | -34.6% | 125,748 |
| model ridge eşik 0.00% | 1,149,648 (+15.0%) | 1,002,675 (+0.3%) | **725,666 (-27.4%)** | -39.3% | 178,930 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 352,870 (-64.7%) | 659,326 (-34.1%) | **465,973 (-53.4%)** | -58.4% | 630,886 |
| model mlp eşik 0.25% | 529,068 (-47.1%) | 601,296 (-39.9%) | **415,839 (-58.4%)** | -58.8% | 482,787 |
| model mlp eşik 0.50% | 1,214,542 (+21.5%) | 839,566 (-16.0%) | **900,489 (-10.0%)** | -38.8% | 533,206 |
| model mlp eşik 0.75% | 1,161,186 (+16.1%) | 929,747 (-7.0%) | **748,449 (-25.2%)** | -37.1% | 222,926 |
| model mlp eşik 1.00% | 1,168,874 (+16.9%) | 905,971 (-9.4%) | **921,830 (-7.8%)** | -27.6% | 129,976 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **725,666 (-27.4%)**, maks düşüş -39.3%, maliyet 178,930. Dışarı korelasyon 0.036.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
