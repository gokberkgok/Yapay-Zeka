# Random Forest Confusion Matrix Aciklamasi

Bu gorsel, Random Forest siniflandirma modelinin "Dusuk / Orta / Yuksek" fiyat siniflarini ne kadar dogru tahmin ettigini gosterir. Confusion matrix, gercek siniflar ile modelin tahmin ettigi siniflarin karsilastirilmasidir.

## Nasil okunur?
- Satirlar: Gercek sinif (yani veri setindeki dogru sinif).
- Sutunlar: Tahmin edilen sinif (modelin cikardigi sonuc).
- Kosegen (diagonal) hucreler: Dogru tahminlerdir.
- Kosegen disi hucreler: Yanlis tahminlerdir.

## Bu matristeki sayilarin anlami
Ornek gorseldeki tablo su sekilde okunur:

### Gercek = Dusuk
- 238 adet "Dusuk" dogru tahmin edilmis.
- 28 adet "Dusuk" yanlislikla "Orta" tahmin edilmis.
- 2 adet "Dusuk" yanlislikla "Yuksek" tahmin edilmis.

### Gercek = Orta
- 149 adet "Orta" dogru tahmin edilmis.
- 57 adet "Orta" yanlislikla "Dusuk" tahmin edilmis.
- 61 adet "Orta" yanlislikla "Yuksek" tahmin edilmis.

### Gercek = Yuksek
- 223 adet "Yuksek" dogru tahmin edilmis.
- 36 adet "Yuksek" yanlislikla "Orta" tahmin edilmis.
- 8 adet "Yuksek" yanlislikla "Dusuk" tahmin edilmis.

## Grafik ne anlatmak istiyor?
- Model "Dusuk" ve "Yuksek" siniflarini daha iyi ayirabiliyor.
- En cok karisiklik "Orta" sinifinda goruluyor. Yani Orta sinifi bazen Dusuk veya Yuksek olarak tahmin edilmis.
- Bu durum beklenen bir sey, cunku Orta sinifi iki uca daha yakin ve sinir bolgesinde kalabiliyor.

## Sunumda nasil anlatilir?
"Bu matris, modelin her sinifta ne kadar dogru tahmin yaptigini gosteriyor. Kosegendeki degerler dogru tahminler. Goruldugu gibi Dusuk ve Yuksek siniflarda basari daha yuksek. Orta sinif ise sinirda kaldigi icin iki tarafa da kayiyor. Bu, modelin genel olarak siniflari ayirabildigini ama orta seviyede daha fazla karisiklik yasadigini gosteriyor."