# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-09

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,099,739 (+10.0%) | 945,084 (-5.5%) | **962,528 (-3.7%)** | -28.2% | 3,045 |
| gece | 518,449 (-48.2%) | 873,286 (-12.7%) | **722,318 (-27.8%)** | -32.1% | 771,288 |
| gunduz | 93,196 (-90.7%) | 564,256 (-43.6%) | **264,264 (-73.6%)** | -73.6% | 470,891 |
| gece_momentum | 650,069 (-35.0%) | 934,219 (-6.6%) | **873,801 (-12.6%)** | -21.2% | 813,700 |
| trend_50 | 895,265 (-10.5%) | 845,140 (-15.5%) | **963,699 (-3.6%)** | -31.7% | 146,475 |
| haftalik_momentum | 899,141 (-10.1%) | 824,364 (-17.6%) | **907,255 (-9.3%)** | -34.7% | 122,380 |
| model ridge eşik 0.00% | 1,170,956 (+17.1%) | 1,002,675 (+0.3%) | **739,115 (-26.1%)** | -39.2% | 176,772 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 355,382 (-64.5%) | 692,504 (-30.7%) | **469,290 (-53.1%)** | -58.0% | 619,651 |
| model mlp eşik 0.25% | 589,210 (-41.1%) | 644,675 (-35.5%) | **463,110 (-53.7%)** | -54.2% | 471,378 |
| model mlp eşik 0.50% | 1,426,766 (+42.7%) | 876,577 (-12.3%) | **1,057,836 (+5.8%)** | -29.5% | 510,853 |
| model mlp eşik 0.75% | 1,162,964 (+16.3%) | 950,735 (-4.9%) | **749,595 (-25.0%)** | -37.2% | 215,942 |
| model mlp eşik 1.00% | 1,192,260 (+19.2%) | 918,963 (-8.1%) | **940,273 (-6.0%)** | -27.6% | 127,180 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **739,115 (-26.1%)**, maks düşüş -39.2%, maliyet 176,772. Dışarı korelasyon 0.034.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
