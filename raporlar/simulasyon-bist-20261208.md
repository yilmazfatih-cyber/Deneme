# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-08

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,104,086 (+10.4%) | 945,084 (-5.5%) | **966,333 (-3.4%)** | -27.9% | 3,050 |
| gece | 519,582 (-48.0%) | 873,286 (-12.7%) | **723,896 (-27.6%)** | -32.0% | 769,117 |
| gunduz | 93,923 (-90.6%) | 564,256 (-43.6%) | **266,324 (-73.4%)** | -73.4% | 470,094 |
| gece_momentum | 645,853 (-35.4%) | 934,219 (-6.6%) | **868,134 (-13.2%)** | -21.2% | 811,085 |
| trend_50 | 899,905 (-10.0%) | 845,140 (-15.5%) | **968,694 (-3.1%)** | -31.7% | 146,483 |
| haftalik_momentum | 897,379 (-10.3%) | 824,364 (-17.6%) | **905,477 (-9.5%)** | -34.7% | 121,561 |
| model ridge eşik 0.00% | 1,170,956 (+17.1%) | 1,002,675 (+0.3%) | **739,115 (-26.1%)** | -39.2% | 176,772 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 355,272 (-64.5%) | 692,504 (-30.7%) | **469,145 (-53.1%)** | -58.0% | 619,651 |
| model mlp eşik 0.25% | 590,488 (-41.0%) | 644,675 (-35.5%) | **464,114 (-53.6%)** | -54.0% | 471,380 |
| model mlp eşik 0.50% | 1,423,523 (+42.4%) | 876,577 (-12.3%) | **1,055,432 (+5.5%)** | -29.5% | 510,849 |
| model mlp eşik 0.75% | 1,160,321 (+16.0%) | 950,735 (-4.9%) | **747,891 (-25.2%)** | -37.2% | 215,940 |
| model mlp eşik 1.00% | 1,192,260 (+19.2%) | 918,963 (-8.1%) | **940,273 (-6.0%)** | -27.6% | 127,180 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **739,115 (-26.1%)**, maks düşüş -39.2%, maliyet 176,772. Dışarı korelasyon 0.034.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
