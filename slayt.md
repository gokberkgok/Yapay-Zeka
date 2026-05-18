# Slayt 1 - Tanitim
- Grup 11 olarak bu projeyi yaptik.
- Proje adi: Ikinci El Arac Fiyat Tahmin Sistemi.
- Kisa ozet: arac ozelliklerine bakip fiyat tahmini yapan bir sistem.
Bu sunumda kullandigimiz veri setini, main.ipynb icinde adim adim yaptiklarimizi ve en sonda ortaya cikan sistemi anlatacagiz. Amacimiz, gercek hayatta olan fiyat problemini veri madenciligi adimlariyla cozmeye calistigimizi gostermek.

Bu projeyi secmemizin nedeni, ikinci el piyasasinda fiyatlarin cok degisken olmasi ve objektif bir fikir vermenin zor olmasi. Biz de bu belirsizligi azaltmak icin veriye dayali bir tahmin modeli kurmaya calistik.

# Slayt 2 - Icerik Plani
- Once veri setini tanidik, sonra temizleme yaptik.
- Kesifci analizlerle veriyi anladik.
- Ozellik muhendisligi ve modelleri denedik.
- En sonda da basit bir arayuz ile testi gosterdik.
Sunum akisi bu sekilde ilerleyecek. Ilk bolumde veri seti ve hedefimizi anlatacagiz. Sonra main.ipynb icinde yaptigimiz temizlik, EDA, ozellik muhendisligi ve modelleme adimlarini anlatacagiz.

Ardindan siniflandirma ve demetleme eklerini paylasacagiz. En sonda da web klasorundeki Streamlit arayuzu ile sistemi nasil kullanabildigimizi gosterecegiz.

# Slayt 3 - Veri Seti ve Amac
- Veri seti: used_cars.csv (marka, model, yil, kilometre, yakit vb.).
- Amacimiz: bu bilgilerden fiyati tahmin etmek.
- Cunku piyasada fiyatlar cok degisiyor ve net bir referans yok.
Bu projenin temel amaci, ikinci el araclarin sahip oldugu ozellikler (marka, model, uretim yili, kilometre, yakit turu, vites tipi vb.) ile piyasa fiyatlari arasindaki iliskiyi makine ogrenmesi algoritmalari kullanarak analiz etmektir. Sistem, girilen arac ozelliklerine gore en gercekci tahmini satis fiyatini hesaplayarak hem alicilar hem de saticilar icin karar destekleyici bir referans modeli sunmayi hedeflemektedir.

Veri seti Kaggle uzerinden alinan kullanilmis arac verilerinden olusuyor. Bu veri setinde hem sayisal hem de kategorik alanlar var. Bu da projeyi daha gercekci ve biraz daha zor hale getiriyor.

# Slayt 4 - Veri On Isleme
- Eksik verileri kontrol ettik ve doldurma yaptik.
- Fiyat ve kilometre alanlarini sayisal hale getirdik.
- Hatali, bos ve uyumsuz degerleri temizledik.
Bu asamada veri setinin daha saglikli hale gelmesini sagladik. Eksik degerleri sayisal sutunlarda medyan, kategorik sutunlarda mod ile tamamladik. Fiyat ve kilometre alanlarinda bulunan sembolleri temizleyip sayisal formata cevirdik.

Burada amacimiz modeli besleyecek veri kalitesini artirmakti. Cunku model ne kadar iyi olursa olsun, kirli veriyle basari dusuyor. Temel temizlik adimlariyla daha tutarli bir veri seti elde ettik.

# Slayt 5 - Veri Kesfi (EDA)
- Fiyat dagilimini ve kilometre-fiyat iliskisini inceledik.
- Marka ve yakit turu gibi kategorik dagilimlara baktik.
- Veri setinin genel yapisini gormus olduk.
Bu bolumde veriyi daha iyi tanimak icin grafikler kullandik. Fiyat dagilimi, kilometre ile fiyat arasindaki iliski ve marka-yakit turu frekanslarini gorduk. Bu sayede verinin nasil dagildigini ve hangi degiskenlerin onemli olabilecegini anladik.

EDA kisminda temel amacimiz “bu veri setinde ne var?” sorusunu cevaplamakti. Ornegin bazi markalarin cok daha fazla gozlem icerdigini, bazi yakit turlerinin az temsil edildigini fark ettik. Bu bilgiler daha sonra model seciminde ve yorumlamada isimize yaradi.

# Slayt 6 - Ozellik Muhendisligi
- Aykiri degerleri IQR yontemi ile baskiladik.
- Model yilindan arac yasi (car_age) ozelligini cikardik.
- Kategorik verileri one-hot ile donusturduk.
Burada veriyi modele daha uygun hale getirdik. Aykiri degerler modelin dengesini bozabildigi icin IQR ile baskiladik. Model yilini dogrudan kullanmak yerine arac yasi ureterek daha anlamli bir ozellik elde ettik. Kategorik degiskenleri one-hot ile sayisallastirdik.

Neden car_age? Cunku fiyat uzerindeki etkiyi genelde “yil” degil “yas” belirliyor. 2010 ve 2011 arasindaki fark baska, 2022 ve 2023 arasindaki fark baska olabilir. Bu nedenle yili dogrudan degil, yas olarak kullandik.

# Slayt 7 - Regresyon Modeli
- Ilk model olarak Coklu Dogrusal Regresyon kurduk.
- MAE, RMSE ve R2 ile performansi olctuk.
- Temel bir referans olarak kullandik.
Ilk olarak basit ve anlasilir bir model kurmak istedik. Bu yuzden Coklu Dogrusal Regresyon ile basladik. MAE, RMSE ve R2 metrikleri ile performansi olctuk ve bunu diger modeller icin bir temel olarak kullandik.

Bu model bize kabaca “veri ile lineer bir iliski var mi?” sorusunun cevabini verdi. Sonraki modellerin iyi olup olmadigini karsilastirirken bu sonucu referans aldik.

# Slayt 8 - Agac Tabanli Modeller
- Karar Agaci ve Random Forest denedik.
- Random Forest genelde daha dengeli sonuc verdi.
- Basit bir parametre aramasi yaptik.
Sonra agac tabanli modellere gectik. Karar Agaci tek basina fazla ezber yapabildigi icin Random Forest daha iyi sonuc verdi. Birden fazla agacin ortalamasini almak daha stabil ve guvenilir tahmin sagladi.

Bu asamada GridSearch ile basit bir arama yaptik ve parametreleri denedik. Amacimiz “mukemmel” ayar bulmak degildi, ama daha iyi bir kombinasyon bulmakti.

# Slayt 9 - Model Karsilastirmasi
- Uc modeli ayni veri ile karsilastirdik.
- Metriklere bakinca Random Forest one cikti.
- Bu yuzden sonrasinda onu kullandik.
Coklu dogrusal regresyon, karar agaci ve optimize edilmis random forest modellerinin kestirim performanslarini karsilastirdik ve yandaki tabloda gosterdik. Ek olarak kisa analiz yaptik. Modellerin basarim degerlendirmesinde MAE, RMSE ve R-Kare metriklerini kullandik.

Ozellikle MAE ve RMSE degerleri bizim icin onemliydi, cunku fiyat tahmininde hata buyuk olursa model guvenilmez olur. Random Forest daha dusuk hata verdigi icin onu tercih ettik.

# Slayt 10 - Siniflandirma (Hafta 8)
- Fiyatlari dusuk, orta, yuksek olarak ayirdik.
- Random Forest ile siniflandirma yaptik.
- Confusion matrix ile dogruluklari gorduk.
Bu haftada fiyat problemine baska bir bakis ekledik. Fiyatlari uc sinifa ayirip siniflandirma modeli kurduk. Random Forest ile tahmin yapip confusion matrix uzerinden hangi siniflarda daha iyi sonuc aldigimizi gorduk.

Bu yaklasim, “net fiyat yerine aracin hangi fiyat seviyesinde oldugu” gibi daha kaba ama pratik bir bilgi veriyor. Kullanici icin bazen bu daha anlasilir olabiliyor.

# Slayt 11 - Demetleme (Hafta 9)
- K-Means ile benzer araclari grupladik.
- Dirsek yontemiyle k degeri secimini gosterdik.
- Fiyat ve kilometreye gore demetleri yorumladik.
Demetleme ile veri icinde benzer araclari gruplamaya calistik. K-Means algoritmasi ile k degerini dirsek yontemi kullanarak sectik. Fiyat ve kilometreye gore olusan gruplari yorumladik ve veri icindeki oruntuleri daha net gorduk.

Buradaki amac, veri icinde “benzer arac profilleri” var mi sorusuna cevap vermekti. Ornegin dusuk kilometre-yuksek fiyat grubunu veya yuksek kilometre-daha dusuk fiyat grubunu ayirabiliyoruz.

# Slayt 12 - Genel Degerlendirme
- Veri temizligi olmadan model iyi calismiyor.
- Ozellik muhendisligi performansi belirgin etkiledi.
- Random Forest dengeli ve guvenilir sonuc verdi.
Bu projenin en buyuk dersi, veriyi dogru hazirlamadan iyi bir sonuc alinamayacagi oldu. Ozellik muhendisligi ve dogru model secimi performansi belirgin sekilde artirdi. Random Forest ise dengeli bir tercih olarak one cikti.

Kisaca, once veriyi duzeltmek, sonra anlamli ozellikler cikarmak ve uygun modeli secmek bizim icin anahtar oldu. Bu adimlarin hepsini main.ipynb uzerinde uyguladik.

# Slayt 13 - Model Tanitimi
- Secilen model: Random Forest.
- Birden fazla karar agacinin ortalamasi gibi dusunulebilir.
- Tek modele gore daha stabil sonuc urettigi icin tercih ettik.
Random Forest modeli, birden fazla karar agacinin sonucunu birlestirerek tahmin yapar. Bu sayede tek bir agacin yaptigi hatalari azaltir ve daha stabil sonuc verir. Projede en guvenilir performansi bu modelden aldik.

Biraz teknik olarak bakarsak, Random Forest bagimsiz birden fazla agac egittigi icin varyansi dusurur. Bu da tahminlerin daha dengeli olmasini saglar.

# Slayt 14 - Streamlit Tanitimi
- Python ile hizli arayuz cikarmaya yariyor.
- Koddan direkt web ekrani olusturabiliyoruz.
- Demo icin pratik ve basit.
Streamlit, Python kodu ile hizli bir sekilde web arayuzu olusturmamizi sagladi. Kod icinde yazdigimiz form alanlari, direkt bir web sayfasina donustu. Bu sayede modeli kolayca test edebildik.

Buradaki amacimiz akademik bir rapordan cikıp, calisan bir demo gosterebilmekti. Streamlit bu noktada bize hiz ve sadelik sagladi.

# Slayt 15 - Arayuz ve Kullanim
- Kullanici arac bilgilerini giriyor.
- Sistem tahmini fiyat donduruyor.
- Hizli tahmin modu: sadece model ve yil giriliyor.
Arayuzde kullanici arac bilgilerini giriyor ve sistem saniyeler icinde tahmini fiyati veriyor. Eger tum bilgiler bilinmiyorsa, sadece model ve yil girilerek hizli tahmin modu kullanilabiliyor. Bu kisim, sistemin kullaniciya nasil hizmet verdigini gosteren en somut bolum.

Bu bolumde neden iki mod oldugunu da soyleyebiliriz: gercek hayatta herkes aracinin tum detayini bilmiyor. Bu yuzden basit bir giris ile tahmin alabilmek faydali oldu.

# Slayt 16 - Kapanis
- Bu projede veri madenciligi adimlarini uyguladik.
- Modelleme, siniflandirma ve demetleme yaptik.
- Tesekkurler.
Genel olarak veri madenciligi surecini bastan sona uyguladik ve farkli yontemleri deneyimledik. Gelecekte daha buyuk veri setleri ve farkli modellerle sistem gelistirilebilir. Dinlediginiz icin tesekkurler.

Eger zaman olsaydi, daha fazla ozellik ekleyip daha iyi bir model denemek isterdik. Ayrica gercek zamanli veri ile calisan bir arayuz de eklenebilirdi.

# Veri Kesfi (EDA) - Detayli Sunum Ornegi
Bu bolumde veri setini tanimak icin farkli grafikler kullandik. Amacimiz, fiyati etkileyen sinyalleri gormek ve modelleme oncesi verinin davranisini anlamakti. EDA bize hangi degiskenlerin on plana cikabilecegi konusunda fikir verdi.

**Segment 1 (Veri Kesfi + Grafikler):**
Bu kisimda fiyat dagilimini ve kilometre-fiyat iliskisini cizdik. Fiyat dagilimi grafigi, veri setinde fiyatlarin hangi araliklarda yogunlastigini gosteriyor. Kilometre-fiyat dagilim grafigi ise kilometre arttikca fiyatin genelde dustugunu gorsel olarak ortaya koyuyor.

**Segment 2 (Kategorik Dagilimlar):**
Bu kisimda en cok gorulen markalari, yakit turu dagilimini ve kaza/hasar durumunu inceledik. Ornegin belirli markalarin daha fazla verisi oldugunu, bazi yakit turlerinin az temsil edildigini gorduk. Bu bilgiler, model kurarken veri dengesini anlamamiz icin onemliydi.

**Segment 4 (Ileri Duzey Gorsellestirme):**
Burada boxplot ile aykiri degerleri, KDE ile olcek etkisini ve korelasyon isiharitasi ile degiskenler arasi iliskiyi gosterdik. Korelasyon isiharitasi, hangi degiskenlerin fiyata daha yakin oldugunu gormemizi sagladi.

Sunumda bu bolume Segment 1, Segment 2 ve Segment 4 ciktilarinin ekran goruntulerini ekleyebilirsiniz. Bu sekilde hem veri dagilimlarini hem de degisken iliskilerini gorsel olarak gostermis olursunuz.

# Ozellik Muhendisligi - Detayli Sunum Ornegi
Bu bolumde modeli daha iyi calistirmak icin veriyi yeniden sekillendirdik. Ham veri dogrudan modele verildiginde performans dusuyor, bu nedenle anlamli yeni ozellikler uretip aykiri degerleri yonettik.

**Segment 5 (Ozellik Muhendisligi ve Donusumler):**
Bu kisimda IQR ile aykiri deger baskilama yaptik. Amacimiz, asiri yuksek fiyat veya kilometre degerlerinin modeli bozmasini engellemekti. Ardindan model_year bilgisini car_age olarak degistirdik; cunku yilin kendisinden cok aracin yasi daha dogrudan fiyat etkisi veriyor. Son olarak kategorik degiskenleri One-Hot Encoding ile sayisallastirdik.

**Segment 6 (Modelleme Oncesi Kodlama):**
Bu kisimda tum metin sutunlarini sayisallastirdik ve df_fe_encoded olusturduk. Burasi modelin sorunsuz egitilebilmesi icin kritik. Ozellikle engine, brand gibi alanlar bu asamada sayisal hale geldi.

Sunumda Segment 5 icindeki kod ve veri seti boyutu ciktisinin ekran goruntusunu ekleyebilirsiniz. Ek olarak Segment 6’da df_fe_encoded olusumunu gostererek “model icin hazir veri” kismine baglayabilirsiniz.

# Modelleme ve Degerlendirme - Detayli Sunum Ornegi
Bu bolumde artik veriyi modele sokuyoruz. Amacimiz “hangi yontem daha iyi fiyat tahmini yapar?” sorusuna cevap bulmakti. O yuzden birden fazla model kurduk ve ayni metriklerle karsilastirdik.

**Segment 6 (Regresyon Baslangici):**
Ilk olarak Coklu Dogrusal Regresyon kurduk. Neden? Cunku bu model baslangic icin referans olur ve lineer iliski var mi yok mu gorebiliriz. Bu modelin cok iyi cikmasi beklenmez ama bize bir taban performans verir.

**Metrikler (MAE, RMSE, R2) neden gerekli?**
MAE bize ortalama hatayi gosterir, RMSE buyuk hatalari daha fazla cezalandirir, R2 ise modelin aciklayabildigi varyansi gosterir. Fiyat tahmininde buyuk hata ciddi problem oldugu icin sadece tek metrik degil, hepsini bir arada kullandik.

**Segment 8 (Karsilastirma Tablosu):**
Bu bolumde uc modelin metriklerini ayni tabloda gorebildik. Sunumda bu tabloyu gostererek “hangi model ne kadar iyi?” sorusuna sayisal cevap veriyoruz. Model secimini buradaki sonuclara gore yaptik.

Sunumda Segment 6 ve Segment 8 ciktilarini gosterip, metriklerin anlamini kisa sekilde aciklamak sunumu guclendirir.

# Random Forest ve Optimizasyon - Detayli Sunum Ornegi
Random Forest kismi projede en kritik yerlerden biri. Neden? Cunku bu veri setinde iliskiler lineer degil, bu yuzden agac tabanli yontemler genelde daha iyi calisiyor.

**Segment 7 (Agac Tabanli Modeller):**
Once Karar Agaci kurduk. Karar Agaci basit ama cok ezber yapabiliyor. Random Forest ise birden fazla agacin ortalamasini aldigi icin bu ezberlemeyi azaltir ve daha dengeli sonuc verir. Bu nedenle Random Forest tercih ettik.

**GridSearch neden var?**
Random Forest’in ayarlari (n_estimators, max_depth gibi) dogru secilmezse performans dusuyor. GridSearch ile farkli kombinasyonlari denedik. Ama amacimiz mukemmel parametre bulmak degildi, makul bir iyilestirme gormekti.

**Feature Importance neden gosteriliyor?**
Random Forest, hangi ozelliklerin fiyati daha fazla etkiledigini soyleyebiliyor. Bu sayede “modelin mantigi” gorunur oluyor ve sunumda bu grafik ile neyin daha etkili oldugunu anlatabiliyoruz.

Sunumda Segment 7 ciktilarini (Random Forest metrikleri + feature importance grafigi) gosterirseniz, hem modelin basarisini hem de yorumlanabilirligini gostermis olursunuz.

# Siniflandirma (Hafta 8) - Detayli Sunum Ornegi
Bu bolumde fiyati net sayi olarak tahmin etmek yerine, fiyati araliga bolerek siniflandirma yaptik. Neden? Cunku bazen “arac dusuk segment mi, orta segment mi?” sorusu kullanici icin daha anlasilir olabilir.

**Segment 9 (Siniflandirma):**
Bu kisimda fiyati “Dusuk, Orta, Yuksek” olarak uc sinifa ayirdik. Ardindan Random Forest siniflandirma modeli kurduk. Modelin cikisi “tahmini fiyat araligi” gibi dusunulebilir.

**Confusion Matrix neden gosteriliyor?**
Confusion matrix, hangi siniflarin dogru tahmin edildigini ve hangi siniflarin karistigini gosterir. Ornegin Orta sinifi bazen Dusuk ile karisabiliyor mu, bunu burada goruruz. Bu sayede siniflandirma modelinin guclu ve zayif yanlarini anlatabiliriz.

Sunumda Segment 9 ciktilarini (siniflandirma raporu + confusion matrix) gosterirseniz, bu bolum somut olur. Ayrica bu bolumde “fiyat segmentasyonu” fikrini anlatmak sunuma zenginlik katar.

# Demetleme (Hafta 9) - Detayli Sunum Ornegi
Bu bolumde ise gozetimsiz ogrenme yaptik. Yani elimizde sinif etiketi yokken veriyi benzerliklerine gore grupladik. Amacimiz, “veri icinde dogal gruplar var mi?” sorusuna cevap aramakti.

**Segment 10 (K-Means Demetleme):**
Burada K-Means algoritmasini kullandik. K-Means, benzer verileri ayni demete koyar. Biz price, milage ve car_age uzerinden gruplama yaptik. Boylece fiyat ve kilometreye gore farkli arac profilleri ortaya cikti.

**Dirsek yontemi neden gerekli?**
K degerini rastgele secmek dogru degil. Dirsek yontemi ile farkli k degerleri icin hata (inertia) hesapladik ve k=3 gibi mantikli bir noktada durduk. Bu grafik, k seciminin mantigini gostermek icin iyi bir gorsel.

Sunumda Segment 10 icindeki dirsek grafigini ve demetleme scatter grafigini gosterirseniz, demetleme bolumu daha anlasilir olur. Bu sayede “veriyi sadece tahmin etmek degil, yapisini anlamak icin de kullandik” mesaji verilir.

# Veri Setini Ilk Tanitma ve Ilk Islemler - Detayli Sunum Ornegi
Bu bolumde veri setini ilk kez yukledik ve veriyle ilgili temel kontrolleri yaptik. Amacimiz “veri nasil gorunuyor, ne kadar temiz, ne kadar eksik var?” sorularina hizli cevap almaktir.

**Segment 1 (Veriyi Yukleme ve Ilk Kontroller):**
Burada used_cars.csv dosyasini okuduk. Ardindan df.info(), df.describe() ve eksik deger kontrollerini kullandik. Bu bize sutun tiplerini, sayisal ozelliklerin temel istatistiklerini ve eksik verileri gosterdi. Sunumda bu ciktilari gostererek “veriye ilk bakis” kismindan bahsedebiliriz.

**Ilk Temizlik Adimlari (Segment 1 icinde):**
Fiyat ve kilometre alanlari string olarak geliyordu. Bu yuzden “$”, “,” ve “mi.” gibi sembolleri temizleyip sayisal formata cevirdik. Bu adim olmadan model egitimi mumkun degildi, cunku algoritmalar sayisal veriye ihtiyac duyar.

Bu bolumde ekranda df.info(), df.describe() ve fiyat-kilometre donusum kodlarini gostermek yeterli olur. Bu kisim, projenin baslangicini ve veriyle ilk temasimizi net olarak anlatir.

**Segment 2 (Eksik Veri ve Kategorik Kesif):**
Bir sonraki adimda eksik veri oranlarini hesapladik. Hangi sutunlarda bosluk var, ne kadar etkiliyor sorusuna cevap verdik. Ardindan marka, yakit turu ve kaza/hasar gibi kategorik alanlarin dagilimini cizdik. Bu bize veri setinin dengesini gosterdi.

Neden bu kisim onemli? Cunku veri dengesizse model belli markalara veya yakit turlerine daha fazla agirlik verebilir. Bu nedenle bu grafikleri sunumda gosterip “veriyi daha iyi tanidik” demek gerekir.

**Segment 3 (Modelleme Oncesi Hazirlik):**
Burada eksik verileri doldurduk, kategorik verileri sayisallastirdik ve veriyi egitim-test olarak ayirdik. Son olarak standardizasyon uyguladik. Bunlar modelin saglikli ogrenebilmesi icin gerekli adimlar.

Bu kisimda ekranda eksik veri kontrol ciktilarini, egitim/test boyutlarini ve standartlastirma ile ilgili kod parcasini gosterebilirsiniz. Bu, veri setini “model icin hazir hale getirdigimizi” anlatir.

# Modelin Arka Plani (train_model.py) - Detayli Sunum Ornegi
Bu bolumde arayuzden bagimsiz olarak, modelin nasil egitildigini ve veriyle nasil calistigini anlatabiliriz. Buradaki amac, “sadece bir arayuz degil, arkasinda tutarli bir model akisimiz var” demektir.

**Veri akisi nasil ilerliyor?**
train_model.py dosyasi, used_cars.csv dosyasini okuyor. Fiyat bilgisini sayisala ceviriyor ve bos fiyatlari temizliyor. Ardindan X ve y ayrimi yapiliyor: X arac ozellikleri, y fiyat.

**Ayni donusumler egitim ve tahminde nasil korunuyor?**
Modelin icine bir Pipeline kurduk. Pipeline icinde add_features fonksiyonu var. Bu fonksiyon milage alanini temizliyor, model_year bilgisinden car_age uretiyor ve model_year sutununu kaldiriyor. Boylece hem egitimde hem tahminde ayni mantik calisiyor.

**Sayisal ve kategorik alanlar neden ayri isleniyor?**
Sayisal alanlarda eksik degerleri medyan ile, kategorik alanlarda en sik deger ile dolduruyoruz. Kategorik alanlar One-Hot Encoding ile sayisala cevriliyor. Bu adimlar olmadan model duzgun egitilemiyor.

**Neden model.pkl olarak kaydediyoruz?**
Modeli bir kere egitip dosyaya kaydediyoruz. Bu, daha sonra ayni modeli tekrar egitmeden dogrudan kullanmamizi sagliyor. Boylece tahmin yapmak icin her seferinde egitim yapmak gerekmiyor.

Sunumda train_model.py icindeki Pipeline yapisini, add_features fonksiyonunu ve modelin kaydedildigi kismi ekran goruntusu ile gosterebilirsiniz. Bu bolum, projenin arka plandaki “model mantigini” net sekilde anlatir.
