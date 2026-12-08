# BMM4111 Makine Öğrenmesi Dönem Ödevi
## Bir Veri Kümesi, Üç Problem

Balıkesir Üniversitesi – Bilgisayar Mühendisliği Bölümü

**Ad Soyad:** Murat Efe Çamoğlu
**Öğrenci No:** ……………………
**Teslim Tarihi:** …… Aralık 2026
**Veri kümesi:** Estimation of Obesity Levels Based on Eating Habits and Physical Condition
**Kaynak:** UCI Machine Learning Repository, #544 (archive.ics.uci.edu/dataset/544)

---

## 1. Veri Tanıma

Veri, Meksika, Peru ve Kolombiya'daki kişilerin beslenme alışkanlıkları ve fiziksel durumlarına ait anket verisidir. Her gözlem bir kişidir. 2111 gözlem, 16 özellik ve 7 sınıflı obezite düzeyi etiketi (`NObeyesdad`) vardır. Özelliklerin bir kısmı sayısal (yaş, boy, kilo, sebze ve su tüketimi, fiziksel aktivite), bir kısmı kategoriktir (cinsiyet, aile öyküsü, atıştırma alışkanlığı). Sınıflar dengelidir (267–351 kayıt).

- **Eksik değer:** Yok.
- **Tekrarlı kayıt:** 24 satır, bölmeden önce silindi; 2087 satır kaldı. Aynı satır hem eğitimde hem testte bulunursa test skoru şişer.
- **Aykırı değer (IQR):** Yaşta 167, öğün sayısında 577 aykırı değer çıktı. Ancak bunlar gerçekçi değerler: veri genç olduğu için 35 yaş üstü aykırı görünüyor, öğün sayısında ise çoğu kişi "3" dediği için IQR çok dar kalıyor. Hiçbir kayıt silinmedi.
- **Tutarsız değer:** Tam sayı olması gereken anket cevaplarının %31–62'si ondalıklı. Bunun nedeni verinin bir kısmının SMOTE ile sentetik üretilmiş olması. Değerler yuvarlanmadan kullanıldı.

## 2. Görevler ve Veri Bölme

Veri bir kez %80 eğitim / %20 test olarak bölündü (stratified, `random_state = 42`); aynı bölme üç görevde de kullanıldı. Her görevde 8 özellik kullanıldı ve bir görevin hedefi diğerlerinde girdi olarak kullanılmadı.

- **Sınıflandırma:** Hedef obezite düzeyi. Kilo ve boy çıkarıldı, çünkü ikisi birlikte BMI'yı yani hedefi doğrudan verir.
- **Regresyon:** Hedef kilo. Obezite etiketi kilodan türetildiği için çıkarıldı; boy kullanıldı.
- **Kümeleme:** Hedef yok. Kilo, boy ve obezite etiketi kullanılmadı.

Sayısal özellikler `StandardScaler` ile ölçeklendi, kategorikler `OneHotEncoder` ile kodlandı. Bu adımlar `Pipeline` içinde olduğu için yalnızca eğitim verisine fit edildi.

## 3. Sınıflandırma

### Yöntem
Hedef, 7 obezite düzeyinden biri olduğu için kategoriktir; sınıflar arasında sıra olsa da aralarındaki fark sayısal değildir. İki model kullanıldı: Random Forest ve yapay sinir ağı (MLP). Model ve ayar seçimi yalnızca eğitim kümesinde 5 katlı çapraz doğrulama ile yapıldı. ANN'de iki mimari ((64,32) ve (128,64)) ve düzenlileştirme katsayısı `alpha` denendi. Baseline olarak en sık sınıfı tahmin eden model kullanıldı.

### Sonuçlar ve Metrikler
Accuracy, precision, recall ve F1 macro ortalamayla hesaplandı. Sınıflar dengeli olduğu için accuracy ile F1 birbirine yakın çıktı. Ana ölçüt olarak her sınıfa eşit ağırlık veren macro F1 seçildi. Random Forest testte Accuracy 0,77, Precision 0,76, Recall 0,76 ve Macro F1 0,76 elde etti.

| Model | CV | Eğitim | Test | Yorum |
|---|---|---|---|---|
| Baseline | 0,04 | 0,04 | 0,04 | Alt sınır |
| Random Forest | 0,77 | 0,99 | 0,76 | En iyi, aşırı uyum var |
| ANN | 0,72 | 0,91 | 0,70 | RF'den zayıf |

### Yorum
İki model de baseline'dan çok daha iyidir. Random Forest hem CV'de hem testte en iyi sonucu verdi. Eğitim ile test arasındaki fark aşırı uyumu gösteriyor. Ağaç derinliğini sınırlamak bu farkı azalttı, ancak doğrulama skorunu da düşürdü; bu yüzden sınırsız model seçildi. ANN'de geniş ağ biraz daha iyi sonuç verdi. `alpha` büyüdükçe aşırı uyum azaldı ama başarı da düştü; en iyi değer 0,001 oldu. Karmaşıklık matrisine göre hataların yarısından fazlası komşu sınıflara yapılıyor. En çok Normal_Weight ve Overweight sınıfları karışıyor, çünkü bu kişilerin alışkanlıkları birbirine çok benziyor.

## 4. Regresyon

### Yöntem
Kilo sürekli bir ölçüm olduğu için problem regresyondur; model her kişi için kilogram cinsinden bir değer tahmin eder. Doğrusal Regresyon ve Random Forest, yalnızca eğitim kümesinde 5 katlı çapraz doğrulama ile karşılaştırıldı. Baseline, herkese ortalama kiloyu tahmin eden modeldir.

### Sonuçlar ve Metrikler
MAE, MSE, RMSE, R² ve MAPE hesaplandı; ana ölçüt RMSE'dir. Tabloda her hücrede eğitim / test değerleri verilmiştir.

| Model | CV RMSE | MAE | RMSE | R² | MAPE % |
|---|---|---|---|---|---|
| Baseline | 26,2 | 21,9 / 21,7 | 26,2 / 26,2 | 0,00 / 0,00 | 28,9 / 28,3 |
| Doğrusal R. | 19,0 | 15,4 / 15,4 | 19,0 / 19,4 | 0,47 / 0,45 | 19,7 / 19,9 |
| Random Forest | 10,1 | 2,2 / 6,6 | 3,7 / 12,1 | 0,98 / 0,79 | 3,0 / 8,8 |

MSE (eğitim / test): Baseline 685 / 687, Doğrusal R. 361 / 376, Random Forest 13 / 147.

### Yorum
Random Forest test hatasını baseline'ın yarısından aşağıya indirdi ve kilodaki değişkenliğin yaklaşık %79'unu açıkladı. Doğrusal Regresyon'da eğitim ve test hataları birbirine yakın ama ikisi de yüksek; bu eksik uyumdur. Random Forest'ta eğitim hatası çok düşük, test hatası ise belirgin şekilde yüksek; bu aşırı uyumdur. Gerçek–tahmin grafiğinde noktalar y = x doğrusu çevresinde toplanıyor, ancak çok düşük ve çok yüksek kilolarda sapma artıyor.

## 5. Kümeleme

### Yöntem
Kümelemede hedef kullanılmaz; algoritma yalnızca birbirine benzeyen gözlemleri gruplar. Bu yüzden "doğru cevap" yoktur. Algoritma olarak KMeans kullanıldı. KMeans Öklid uzaklığına dayandığı için ölçekleme gereklidir; aksi hâlde değer aralığı geniş olan yaş, uzaklığı tek başına belirler. Ölçekleyici yalnızca eğitim verisine fit edildi.

### Küme Sayısı Gerekçesi
k = 2 ile 10 arasındaki değerler denendi. Silhouette skoru k = 3'te yerel en yüksek değere ulaştı (0,19). Dirsek yöntemi de 3 civarını gösterdi. Bu yüzden k = 3 seçildi.

### Yorum
Bulunan kümeler:
- Aile öyküsü güçlü, orta yaşlı yetişkinler (%19)
- Sebze tüketimi yüksek genç kadınlar (%40)
- Sebze tüketimi düşük genç erkekler (%41)

Kümeleri ayıran başlıca özellikler yaş, cinsiyet ve beslenmedir. Silhouette skorunun düşük olması, kümelerin keskin biçimde ayrılmadığını gösteriyor. Kümeleme bittikten sonra yapılan karşılaştırmada, ilk kümedeki kişilerin büyük çoğunluğunun fazla kilolu veya obez olduğu görüldü.

## 6. Veri Sızıntısı ve Deney Tasarımı

Veri tekrarlar silindikten sonra bir kez bölündü. Ön işleme `Pipeline` içinde olduğu için çapraz doğrulamanın her katında yalnızca o katın eğitim kısmından öğrenildi. Test kümesi yalnızca en sonda, bir kez kullanıldı. Olası bir sızıntı senaryosu şudur: obezite sınıfları kilo/boy² formülüyle tanımlandığı için sınıflandırmada kilo ve boy birlikte kullanılsaydı model formülü öğrenirdi. Bu yüzden ikisi de çıkarıldı. Sonuçların tekrar üretilebilmesi için rastgelelik içeren tüm adımlarda `random_state = 42` kullanıldı.

## 7. Sonuç

Aynı veri kümesinden yalnızca hedef değiştirilerek üç problem kuruldu. Hedef obezite düzeyi olduğunda sınıflandırma, kilo olduğunda regresyon, hedef olmadığında kümeleme ortaya çıktı. Hedef değişince kullanılabilecek özellikler ve değerlendirme ölçütleri de değişti. İki gözetimli problemde de Random Forest en iyi sonucu verdi, ancak aşırı uyum gösterdi.

**GitHub:** https://github.com/MuratEfeCamoglu/ML_DonemOdevi
