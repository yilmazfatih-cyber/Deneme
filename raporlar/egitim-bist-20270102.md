Kayma kıyası (sıralama yalnız train korelasyonuna göre; test sütunu seçimde kullanılmaz):
 kayma_dk  train_kor  train_islem train_ort_net test_ort_net(bilgi)
       45   0.112724            0          None                None
       30   0.102980            0          None                None
        0   0.097363            0          None                None
       15   0.064541            0          None                None

Kayma 0 dk, 39 hisse, eşik %0.50 (masraf sonrası)
[train] karar 107259, AL 0 (0.0%) | isabet - | AL başına net - | toplam net +0.00% | Sharpe - | al-tut -36.35% | tahmin-gerçek kor. 0.047
[test] karar 28330, AL 0 (0.0%) | isabet - | AL başına net - | toplam net +0.00% | Sharpe - | al-tut -22.70% | tahmin-gerçek kor. 0.010
Eşik taraması (yalnız train):
  esik  islem  ort_net  toplam_net
0.0000      0      NaN      0.0000
0.0025      0      NaN      0.0000
0.0050      0      NaN      0.0000
0.0075      0      NaN      0.0000
0.0100      0      NaN      0.0000
0.0150      0      NaN      0.0000
Model: veri/saatlik/model_bist_kayma0.json
Sonuç: test günlerinde eşiği geçen hiç karar yok. Model henüz işlem önermiyor.
