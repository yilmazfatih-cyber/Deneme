# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-07

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,118,157 (+11.8%) | 945,191 (-5.5%) | **978,648 (-2.1%)** | -27.0% | 3,069 |
| gece | 520,592 (-47.9%) | 873,050 (-12.7%) | **725,304 (-27.5%)** | -31.9% | 766,912 |
| gunduz | 95,507 (-90.4%) | 564,473 (-43.6%) | **270,816 (-72.9%)** | -72.9% | 469,301 |
| gece_momentum | 645,856 (-35.4%) | 934,296 (-6.6%) | **868,138 (-13.2%)** | -21.0% | 808,735 |
| trend_50 | 901,128 (-9.9%) | 845,174 (-15.5%) | **970,010 (-3.0%)** | -30.9% | 145,770 |
| haftalik_momentum | 902,663 (-9.7%) | 824,509 (-17.5%) | **910,809 (-8.9%)** | -34.1% | 121,577 |
| model ridge eşik 0.00% | 1,169,935 (+17.0%) | 1,002,675 (+0.3%) | **738,471 (-26.2%)** | -39.3% | 176,732 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 358,052 (-64.2%) | 692,005 (-30.8%) | **472,816 (-52.7%)** | -57.6% | 617,344 |
| model mlp eşik 0.25% | 601,213 (-39.9%) | 644,621 (-35.5%) | **472,544 (-52.7%)** | -53.2% | 469,980 |
| model mlp eşik 0.50% | 1,448,472 (+44.8%) | 877,252 (-12.3%) | **1,073,929 (+7.4%)** | -29.3% | 508,460 |
| model mlp eşik 0.75% | 1,178,803 (+17.9%) | 950,893 (-4.9%) | **759,804 (-24.0%)** | -37.1% | 213,817 |
| model mlp eşik 1.00% | 1,192,260 (+19.2%) | 918,963 (-8.1%) | **940,273 (-6.0%)** | -27.6% | 127,180 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **738,471 (-26.2%)**, maks düşüş -39.3%, maliyet 176,732. Dışarı korelasyon 0.034.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
