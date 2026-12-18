# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-18

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,118,513 (+11.9%) | 938,930 (-6.1%) | **978,960 (-2.1%)** | -28.2% | 3,069 |
| gece | 510,362 (-49.0%) | 862,947 (-13.7%) | **711,051 (-28.9%)** | -33.8% | 786,276 |
| gunduz | 92,326 (-90.8%) | 560,527 (-43.9%) | **261,796 (-73.8%)** | -73.9% | 476,466 |
| gece_momentum | 633,034 (-36.7%) | 920,050 (-8.0%) | **850,903 (-14.9%)** | -22.7% | 831,720 |
| trend_50 | 928,697 (-7.1%) | 826,440 (-17.4%) | **999,687 (-0.0%)** | -31.7% | 151,256 |
| haftalik_momentum | 932,666 (-6.7%) | 825,436 (-17.5%) | **941,083 (-5.9%)** | -34.7% | 124,917 |
| model ridge eşik 0.00% | 1,149,655 (+15.0%) | 987,028 (-1.3%) | **725,670 (-27.4%)** | -39.2% | 181,188 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 367,169 (-63.3%) | 678,224 (-32.2%) | **484,856 (-51.5%)** | -58.1% | 628,657 |
| model mlp eşik 0.25% | 574,369 (-42.6%) | 623,578 (-37.6%) | **451,445 (-54.9%)** | -56.1% | 479,572 |
| model mlp eşik 0.50% | 1,368,955 (+36.9%) | 850,953 (-14.9%) | **1,014,974 (+1.5%)** | -31.1% | 526,436 |
| model mlp eşik 0.75% | 1,176,648 (+17.7%) | 942,926 (-5.7%) | **758,415 (-24.2%)** | -37.2% | 220,500 |
| model mlp eşik 1.00% | 1,192,260 (+19.2%) | 918,963 (-8.1%) | **940,273 (-6.0%)** | -27.6% | 127,180 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **725,670 (-27.4%)**, maks düşüş -39.2%, maliyet 181,188. Dışarı korelasyon 0.034.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
