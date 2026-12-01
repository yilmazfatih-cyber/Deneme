# Strateji simülasyonu — BIST — 2024-11-11 → 2026-11-30

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,153,331 (+15.3%) | 977,415 (-2.3%) | **1,009,433 (+0.9%)** | -26.8% | 3,115 |
| gece | 533,732 (-46.6%) | 883,056 (-11.7%) | **743,611 (-25.6%)** | -30.1% | 755,760 |
| gunduz | 99,014 (-90.1%) | 584,075 (-41.6%) | **280,762 (-71.9%)** | -72.6% | 465,152 |
| gece_momentum | 659,694 (-34.0%) | 944,869 (-5.5%) | **886,739 (-11.3%)** | -20.4% | 795,460 |
| trend_50 | 911,716 (-8.8%) | 863,569 (-13.6%) | **981,407 (-1.9%)** | -30.5% | 143,089 |
| haftalik_momentum | 931,685 (-6.8%) | 850,507 (-14.9%) | **940,093 (-6.0%)** | -33.2% | 118,546 |
| model ridge eşik 0.00% | 1,285,654 (+28.6%) | 1,101,849 (+10.2%) | **811,513 (-18.8%)** | -39.3% | 172,144 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 383,477 (-61.7%) | 721,543 (-27.8%) | **506,390 (-49.4%)** | -56.0% | 610,620 |
| model mlp eşik 0.25% | 653,274 (-34.7%) | 669,386 (-33.1%) | **513,463 (-48.7%)** | -50.4% | 462,848 |
| model mlp eşik 0.50% | 1,461,081 (+46.1%) | 896,075 (-10.4%) | **1,083,278 (+8.3%)** | -29.3% | 498,722 |
| model mlp eşik 0.75% | 1,187,032 (+18.7%) | 960,031 (-4.0%) | **765,108 (-23.5%)** | -37.1% | 209,217 |
| model mlp eşik 1.00% | 1,200,582 (+20.1%) | 927,794 (-7.2%) | **946,837 (-5.3%)** | -27.6% | 121,488 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **811,513 (-18.8%)**, maks düşüş -39.3%, maliyet 172,144. Dışarı korelasyon 0.042.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
