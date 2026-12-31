# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-31

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,158,055 (+15.8%) | 930,580 (-6.9%) | **1,013,568 (+1.4%)** | -28.2% | 3,121 |
| gece | 507,195 (-49.3%) | 853,128 (-14.7%) | **706,639 (-29.3%)** | -34.5% | 805,338 |
| gunduz | 91,126 (-90.9%) | 558,571 (-44.1%) | **258,395 (-74.2%)** | -74.7% | 483,420 |
| gece_momentum | 632,951 (-36.7%) | 915,241 (-8.5%) | **850,792 (-14.9%)** | -23.8% | 854,869 |
| trend_50 | 960,401 (-4.0%) | 824,660 (-17.5%) | **1,033,814 (+3.4%)** | -31.7% | 155,383 |
| haftalik_momentum | 962,011 (-3.8%) | 819,065 (-18.1%) | **970,693 (-2.9%)** | -34.6% | 127,217 |
| model ridge eşik 0.00% | 1,181,918 (+18.2%) | 1,002,675 (+0.3%) | **746,035 (-25.4%)** | -39.3% | 183,340 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 375,392 (-62.5%) | 659,326 (-34.1%) | **495,713 (-50.4%)** | -58.4% | 637,870 |
| model mlp eşik 0.25% | 556,830 (-44.3%) | 601,296 (-39.9%) | **437,659 (-56.2%)** | -58.8% | 489,036 |
| model mlp eşik 0.50% | 1,308,869 (+30.9%) | 839,566 (-16.0%) | **970,425 (-3.0%)** | -38.8% | 541,962 |
| model mlp eşik 0.75% | 1,181,558 (+18.2%) | 929,747 (-7.0%) | **761,580 (-23.8%)** | -37.1% | 225,193 |
| model mlp eşik 1.00% | 1,189,381 (+18.9%) | 905,971 (-9.4%) | **938,002 (-6.2%)** | -27.6% | 132,767 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **746,035 (-25.4%)**, maks düşüş -39.3%, maliyet 183,340. Dışarı korelasyon 0.040.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
