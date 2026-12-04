# Strateji simülasyonu — BIST — 2024-11-11 → 2026-12-04

Başlangıç 1,000,000 TRY; 39 hisse; tek yön maliyet 0.15%.
Ödül = log(W_T/W_0) − maks düşüş. Seçim penceresi ilk 12 ay (→ 2025-11-11); ileriye yürüyen ölçüm sonrası.

| Strateji | Tüm dönem (geriye bakışlı) | Yalnız test günleri | İleriye yürüyen | Maks düşüş (ileri) | Maliyet (ileri) |
|---|---|---|---|---|---|
| al_tut | 1,131,174 (+13.1%) | 945,084 (-5.5%) | **990,041 (-1.0%)** | -26.8% | 3,086 |
| gece | 530,033 (-47.0%) | 873,286 (-12.7%) | **738,457 (-26.2%)** | -30.6% | 764,744 |
| gunduz | 95,469 (-90.5%) | 564,256 (-43.6%) | **270,709 (-72.9%)** | -72.9% | 468,475 |
| gece_momentum | 653,125 (-34.7%) | 934,219 (-6.6%) | **877,909 (-12.2%)** | -20.4% | 805,860 |
| trend_50 | 909,824 (-9.0%) | 845,140 (-15.5%) | **979,371 (-2.1%)** | -30.5% | 145,044 |
| haftalik_momentum | 900,143 (-10.0%) | 824,364 (-17.6%) | **908,266 (-9.2%)** | -34.1% | 120,747 |
| model ridge eşik 0.00% | 1,170,956 (+17.1%) | 1,002,675 (+0.3%) | **739,115 (-26.1%)** | -39.2% | 176,772 |
| model ridge eşik 0.25% | 1,045,569 (+4.6%) | 1,000,000 (+0.0%) | **970,571 (-2.9%)** | -16.0% | 19,684 |
| model ridge eşik 0.50% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 0.75% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model ridge eşik 1.00% | 1,000,000 (+0.0%) | 1,000,000 (+0.0%) | **1,000,000 (+0.0%)** | 0.0% | 0 |
| model mlp eşik 0.00% | 363,361 (-63.7%) | 692,504 (-30.7%) | **479,827 (-52.0%)** | -57.0% | 617,092 |
| model mlp eşik 0.25% | 602,251 (-39.8%) | 644,675 (-35.5%) | **473,360 (-52.7%)** | -53.1% | 468,840 |
| model mlp eşik 0.50% | 1,434,521 (+43.5%) | 876,577 (-12.3%) | **1,063,586 (+6.4%)** | -29.5% | 507,647 |
| model mlp eşik 0.75% | 1,177,065 (+17.7%) | 950,735 (-4.9%) | **758,684 (-24.1%)** | -37.2% | 213,678 |
| model mlp eşik 1.00% | 1,192,260 (+19.2%) | 918,963 (-8.1%) | **940,273 (-6.0%)** | -27.6% | 127,180 |

Seçim penceresi ödülüne göre seçilen model: **ridge, eşik 0.00%** → ileriye yürüyen sonuç **739,115 (-26.1%)**, maks düşüş -39.2%, maliyet 176,772. Dışarı korelasyon 0.037.

Okuma kılavuzu: 'Tüm dönem' sütunu seçimin yapıldığı veriyi de kapsar, şişkindir. 'İleriye yürüyen' sütunu bugünkü paraya en yakın dürüst tahmindir. Hiçbir strateji al-tut'u ileriye yürüyen ölçümde anlamlı ve maliyet sonrası geçmiyorsa, cevap 'al-tut ya da nakit'tir.

Yatırım tavsiyesi değildir.
