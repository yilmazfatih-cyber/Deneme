# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-02

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,169,736 (+17.0%) | 977,415 (-2.3%) | **1,023,792 (+2.4%)** | -26.8% | 3,137 |
| gece | 536,093 (-46.4%) | 883,056 (-11.7%) | **746,900 (-25.3%)** | -30.2% | 760,246 |
| gunduz | 98,787 (-90.1%) | 584,075 (-41.6%) | **280,117 (-72.0%)** | -72.6% | 466,831 |
| gece_momentum | 660,946 (-33.9%) | 944,869 (-5.5%) | **888,422 (-11.2%)** | -20.4% | 800,801 |
| trend_50 | 929,288 (-7.1%) | 863,569 (-13.6%) | **1,000,322 (+0.0%)** | -30.5% | 143,970 |
| haftalik_momentum | 928,400 (-7.2%) | 850,507 (-14.9%) | **936,778 (-6.3%)** | -33.2% | 119,675 |
| model ridge eşik 0.00% | 1,281,800 (+28.2%) | 1,101,849 (+10.2%) | **809,080 (-19.1%)** | -39.3% | 174,576 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 375,453 (-62.5%) | 721,543 (-27.8%) | **495,794 (-50.4%)** | -56.4% | 613,160 |
| model mlp eşik 0.25% | 625,492 (-37.5%) | 669,386 (-33.1%) | **491,627 (-50.8%)** | -52.1% | 465,672 |
| model mlp eşik 0.50% | 1,465,366 (+46.5%) | 896,075 (-10.4%) | **1,086,456 (+8.6%)** | -29.3% | 505,251 |
| model mlp eşik 0.75% | 1,186,563 (+18.7%) | 960,031 (-4.0%) | **764,806 (-23.5%)** | -37.1% | 213,825 |
| model mlp eşik 1.00% | 1,200,109 (+20.0%) | 927,794 (-7.2%) | **946,463 (-5.4%)** | -27.6% | 127,190 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **809,080 (-19.1%)**, maks düşüş -39.3%, maliyet 174,576. Dışarı korelasyon 0.039.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
