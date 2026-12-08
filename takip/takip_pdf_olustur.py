"""
BMM4111 Makine Öğrenmesi Dönem Ödevi – Proje Takip PDF'i üretici.

Kullanım (proje klasöründen):
    python takip/takip_pdf_olustur.py

Güncelleme: Yalnız aşağıdaki "VERİ" bölümündeki listeleri/sözlükleri değiştirin,
betiği yeniden çalıştırın. Durum değerleri: "TAMAM", "KISMEN", "BEKLIYOR".
"""
import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)

BURASI = os.path.dirname(os.path.abspath(__file__))
PROJE = os.path.dirname(BURASI)
CIKTI = os.path.join(BURASI, "Proje_Takip.pdf")

# =====================================================================
# VERİ – ilerledikçe burayı güncelle
# =====================================================================
GUNCELLEME_TARIHI = "8 Aralık 2026"
SON_TESLIM = "20 Aralık 2026, 23:59"

GENEL_DURUM = [
    # (Bölüm, Durum, Kısa not)
    ("Veri kümesi seçimi", "TAMAM", "UCI Obesity Levels, 2.111 × 17"),
    ("Veri tanıma ve temizleme", "TAMAM", "Eksik, tekrarlı, aykırı ve tutarsız değer analizi yapıldı"),
    ("Görev tanımları ve bölme", "TAMAM", "3 görev × 8 özellik; %80/%20, stratified, seed=42"),
    ("3.1 Sınıflandırma", "TAMAM", "RF test Macro F1 = 0.758 (baseline 0.041)"),
    ("3.2 Regresyon", "TAMAM", "RF test RMSE = 12.1 kg, R² = 0.79 (baseline 26.2 kg)"),
    ("3.3 Kümeleme", "TAMAM", "KMeans k=3: orta yaşlılar / genç kadınlar / genç erkekler"),
    ("3.4 Veri sızıntısı ve deney tasarımı", "TAMAM", "Üç görevde de uygulandı; raporda tartışılacak"),
    ("GitHub deposu + README", "TAMAM", "Depo açık; README, requirements.txt eklendi"),
    ("El yazısı rapor", "BEKLIYOR", "Öğrenci tarafından yazılacak"),
    ("Sözlü savunma hazırlığı", "BEKLIYOR", ""),
]

# Hocanın istekleri – ödev belgesindeki maddeler
ISTEKLER = {
    "2. Veri Kümesi": [
        ("En az 8 özellik, en az 1000 gözlem", "TAMAM", "16 özellik, 2.087 gözlem (temizleme sonrası)"),
        ("Sayısal ve kategorik değişkenler", "TAMAM", "8 sayısal, 8 kategorik (hedef dahil)"),
        ("Sürekli sayısal alan (regresyon hedefi)", "TAMAM", "Weight (kg)"),
        ("Sınıflandırmaya uygun yapı", "TAMAM", "NObeyesdad, 7 sınıf"),
        ("Açık kaynak, kaynak raporda belirtilecek", "TAMAM", "UCI #544 – notebook girişinde yazılı"),
    ],
    "3.1 Sınıflandırma": [
        ("1. Problem tanımı: gözlem, X, y; y neden kategorik", "TAMAM", "Notebook Bölüm 4 başında"),
        ("2. Önce bölme (gerekirse stratified); ön işlemeyi yalnız eğitimden öğren", "TAMAM", "Pipeline + ColumnTransformer"),
        ("3. En az 2 algoritma, biri ANN; seçim yalnız eğitimde CV ile", "TAMAM", "Random Forest + MLP, 5-fold StratifiedKFold"),
        ("3. ANN için hiperparametre/mimari denemesi ve yorumu", "TAMAM", "Mimari (64,32)/(128,64) + alpha denemesi"),
        ("4. Baseline ve karşılaştırma", "TAMAM", "DummyClassifier(most_frequent)"),
        ("5. Karmaşıklık matrisi; Acc, Prec, Rec, F1 (macro)", "TAMAM", "figures/siniflandirma_karmasiklik_matrisi.png"),
        ("5. Dengesizlik varsa metrik tartışması", "TAMAM", "Sınıflar dengeli (267–351); macro F1 gerekçesi yazıldı"),
        ("6. Eğitim/test birlikte; aşırı/eksik uyum yorumu", "TAMAM", "Fark ≈ 0.23; GridSearch ile analiz edildi"),
        ("Sonuç tablosu (Model / CV / Eğitim / Test / Yorum)", "TAMAM", "Bu belgede Bölüm 4"),
    ],
    "3.2 Regresyon": [
        ("1. Problem tanımı: hedef neden sayısal, model ne üretecek", "TAMAM", "Notebook Bölüm 5 başında"),
        ("2. Aynı bölme ve yalnız-eğitimden-fit ilkesi", "TAMAM", "Aynı train_idx/test_idx; Pipeline içinde ön işleme"),
        ("3. En az 2 model; yalnız eğitimde CV ile karşılaştırma", "TAMAM", "Doğrusal Regresyon + Random Forest; 5-fold KFold"),
        ("4. Baseline (ortalama tahmini)", "TAMAM", "DummyRegressor(mean)"),
        ("5. MAE, MSE, RMSE, R² (+MAPE); eğitim/test; aşırı uyum", "TAMAM", "MAPE dahil; RF aşırı uyum, LR eksik uyum"),
        ("5. Gerçek–tahmin grafiği", "TAMAM", "figures/regresyon_gercek_tahmin.png"),
        ("Sonuç tablosu (CV, MAE, MSE, RMSE, R², MAPE: eğitim / test)", "TAMAM", "Bu belgede Bölüm 4"),
    ],
    "3.3 Kümeleme": [
        ("1. Neden gözetimsiz, neden 'doğru cevap' yok", "TAMAM", "Notebook Bölüm 6 başında"),
        ("2. Ölçekleme gerekçesi ve uygulaması", "TAMAM", "Öklid uzaklığı; StandardScaler yalnız eğitime fit"),
        ("3. Algoritma; küme sayısı gerekçesi (dirsek / silhouette)", "TAMAM", "KMeans; k=3 (silhouette yerel tepe + dirsek)"),
        ("4. Kümelerin alan anlamıyla yorumu", "TAMAM", "Küme profilleri + PCA + sonradan obezite kontrolü"),
    ],
    "3.4 Veri Sızıntısı ve Deney Tasarımı": [
        ("Bölme nasıl yapıldı; ön işleme yalnız eğitimden mi", "TAMAM", "Üç görevde de Pipeline / yalnız eğitime fit"),
        ("Olası bir sızıntı senaryosu ve önlemi", "TAMAM", "Height/Weight, tekrarlı satırlar, NObeyesdad→Weight"),
        ("Yeniden üretilebilirlik (seed vb.)", "TAMAM", "random_state=42; Run all aynı sonucu veriyor"),
    ],
    "4. Rapor (el yazısı)": [
        ("İlk sayfa: ad-soyad, numara, tarih, veri kümesi ve kaynağı", "BEKLIYOR", ""),
        ("Veri tanıma: gözlem, özellikler, eksik/aykırı/tutarsız", "BEKLIYOR", "İçerik hazır (Bölüm 3)"),
        ("Sınıflandırma ve regresyon: yöntem, tablo, yorum", "BEKLIYOR", "İkisinin de içeriği hazır"),
        ("Kümeleme: yöntem, k gerekçesi, yorum", "BEKLIYOR", "İçerik hazır"),
        ("Veri sızıntısı ve deney tasarımı tartışması", "BEKLIYOR", ""),
        ("Sonuç: aynı veriden üç problem nasıl doğdu", "BEKLIYOR", ""),
        ("GitHub bağlantısı (en sonda, okunaklı)", "BEKLIYOR", ""),
        ("Sayfalar sıralı numaralı; CamScanner ile tek PDF", "BEKLIYOR", ""),
        ("PDF adı: OgrenciNo_Ad_Soyad_ML_F26.pdf", "BEKLIYOR", ""),
        ("Asıl kâğıtlar elden teslim", "BEKLIYOR", ""),
    ],
    "4.1 GitHub": [
        ("Sonuçları yeniden üreten, yorumlanmış kod (Colab açılabilir)", "TAMAM", "Run all temiz ortamda uyarısız; README'de Colab adımları"),
        ("README: veri kaynağı ve çalıştırma adımları", "TAMAM", "Veri kaynağı, kurulum, Colab ve yerel çalıştırma"),
        ("Kısa, anlamlı depo adı; link kısaltıcı yok", "BEKLIYOR", ""),
    ],
}

# Yapılanlar – sırayla (kronolojik)
YAPILANLAR = [
    ("Veri yükleme ve ilk inceleme",
     "UCI CSV okundu: 2.111 satır × 17 sütun. Sütun tipleri, eksik değer (yok), sınıf dağılımı ve "
     "temel istatistikler incelendi."),
    ("Tekrarlı kayıt temizliği",
     "24 tekrarlı satır bölmeden önce silindi → 2.087 satır. Aynı satırın hem eğitim hem testte "
     "bulunmasını (sızıntı) önler."),
    ("Aykırı değer analizi (IQR)",
     "Age 167 (%8), NCP 577 (%28), Height ve Weight 1'er aykırı. Hepsi gerçekçi/geçerli değerler; "
     "NCP'de IQR, dar dağılımlı kesikli değişken için uygun değil. Hiçbir kayıt silinmedi."),
    ("Tutarsız değer analizi",
     "Anket sütunlarının %31–62'si ondalıklı (SMOTE sentetik verisi); yuvarlanmadı, sürekli kullanıldı. "
     "Aralık dışı değer ve kategorik yazım hatası yok. Etiketlerin %4.9'u BMI aralığıyla uyumsuz "
     "(sınır gürültüsü)."),
    ("Üç görevin tanımı",
     "Her görev için 8 özellik seçildi. Sınıflandırmadan Height/Weight, regresyondan NObeyesdad, "
     "kümelemeden Weight/NObeyesdad/Height çıkarıldı (hedef çapraz kullanımı yasak)."),
    ("Eğitim/test bölmesi",
     "%80/%20 (1.669 / 418), stratify=NObeyesdad, random_state=42. Aynı indeksler üç görevde ortak."),
    ("Sınıflandırma – ön işleme",
     "StandardScaler (sayısal) + OneHotEncoder (kategorik), ColumnTransformer ile Pipeline içinde."),
    ("Sınıflandırma – CV karşılaştırması",
     "5-fold StratifiedKFold, yalnız eğitimde. Baseline 0.041, RF 0.768 Macro F1."),
    ("ANN mimari denemesi",
     "(64,32): 0.712 → (128,64): 0.719 Macro F1. Büyük mimari biraz daha iyi."),
    ("RF hiperparametre ayarı (GridSearchCV)",
     "max_depth × min_samples_leaf (16 kombinasyon). En iyi: varsayılan. Sınırlamak farkı 0.22→0.08'e "
     "indiriyor ama doğrulama skoru da 0.77→0.66'ya düşüyor."),
    ("ANN alpha (L2) denemesi",
     "max_iter=2000 ile yakınsama sağlandı. En iyi alpha=0.001 (CV 0.721)."),
    ("Nihai test değerlendirmesi",
     "Test kümesi ilk ve tek kez kullanıldı. RF test Macro F1 0.758 (CV 0.768 ile tutarlı)."),
    ("Karmaşıklık matrisi ve sınıf raporu",
     "98/418 hata; %55'i komşu sınıfa, 2+ düzey uzak 44 hatanın 27'si Normal–Obesity_I orta bandında. "
     "Type III F1 0.99, Normal 0.58."),
    ("Notebook düzeni",
     "Boş hücreler silindi, başlık/açıklama hücreleri eklendi, hücre sırası Run all için düzeltildi, "
     "veri yolu taşınabilir yapıldı."),
    ("Regresyon – problem ve ön işleme",
     "Hedef Weight (kg). X: Gender, Age, Height, family_history, FAVC, FCVC, NCP, FAF. NObeyesdad yok. "
     "Ayrı ön işleyici (Height dahil), Pipeline içinde."),
    ("Regresyon – CV karşılaştırması",
     "5-fold KFold, yalnız eğitimde, birincil ölçüt RMSE. Baseline 26.2, Doğrusal 19.0, RF 10.1 kg."),
    ("Regresyon – RF ayarı (GridSearchCV)",
     "En iyi: varsayılan. Sınırlamak farkı 6.3→2.1 kg'a indiriyor ama CV RMSE 10.1→11.9 kg'a kötüleşiyor."),
    ("Regresyon – nihai test",
     "RF test: MAE 6.6, RMSE 12.1 kg, R² 0.79, MAPE %8.8. Doğrusal: RMSE 19.4, R² 0.45."),
    ("Regresyon – hata analizi",
     "Gerçek-tahmin grafiği. Büyük hatalar uç kilolarda (<60, 120+). Olası orijinal kayıtlarda MAE 9.9, "
     "sentetiklerde 5.5 kg → test skoru gerçek kişiler için iyimser olabilir."),
    ("Kümeleme – ön işleme",
     "8 özellik (Weight, NObeyesdad, Height yok). StandardScaler + OneHotEncoder yalnız eğitime fit; "
     "test aynı parametrelerle dönüştürüldü."),
    ("Kümeleme – k seçimi",
     "k=2..10 için inertia ve silhouette. Silhouette k=3'te yerel tepe (0.194), dirsek k=3–4. k=3 seçildi."),
    ("Kümeleme – KMeans ve profiller",
     "Eğitimde fit, test predict ile atandı. Silhouette eğitim 0.194 / test 0.190 (kararlı). "
     "Kümeler: orta yaşlı aile öykülü (%19), genç kadın (%40), genç erkek (%41)."),
    ("Kümeleme – görselleştirme ve kontrol",
     "PCA ile 2 boyut. Sonradan obezite dağılımı: küme 0 riskli; Type III yalnız küme 1'de (sentetik veri etkisi)."),
    ("Genel kontrol (baştan sona)",
     "Tüm fit çağrıları yalnız eğitim verisinde; test her görevde yalnız son değerlendirmede. İki temiz "
     "çalıştırmada 60 çıktının hepsi birebir aynı, hata ve uyarı yok (~100 sn). Son pipeline'lara kendi "
     "ön işleyici kopyaları (clone) verildi."),
    ("Son düzeltmeler (8 Aralık)",
     "Sınıflandırma yorum hücresi eklendi. Kullanılmayan özelliklerin gerekçesi yazıldı; özellik seti "
     "duyarlılık kontrolü eklendi (tüm özelliklerle CV: F1 0.768→0.841, RMSE 10.15→8.53 kg; ana sonuçlar "
     "değişmedi). Sentetik/orijinal ayrımı tüm anket sütunlarını kapsayacak şekilde genişletildi. "
     "Yeni kütüphane sürümlerindeki uyarılar giderildi. README, requirements.txt, .gitignore eklendi."),
]

# Veri tanıma bulguları
VERI_TANIMA = [
    ("Boyut", "2.111 × 17 → tekrarlar silindikten sonra 2.087 × 17"),
    ("Eksik değer", "Yok"),
    ("Tekrarlı kayıt", "24 → silindi"),
    ("Sınıf dağılımı", "267 – 351 arası; yaklaşık dengeli"),
    ("Aykırı değer (IQR)", "Age 167, NCP 577, Height 1, Weight 1 → gerçekçi; silinmedi"),
    ("Tutarsız değer", "Anket sütunlarında %31–62 ondalıklı (SMOTE); Age %66 ondalıklı"),
    ("Etiket – BMI uyumu", "%4.9 uyumsuz; sınıf sınırlarında"),
    ("Sınırlılık", "Verinin ≈ %77'si SMOTE ile sentetik"),
    ("Kullanılmayan özellikler", "SMOKE, SCC, CALC, MTRANS, TUE (ve kısmen CH2O, NCP); gerekçe notebook Bölüm 2"),
]

# Ödev formatındaki sınıflandırma tablosu (Macro F1)
SINIFLANDIRMA_TABLO = [
    ("Model", "CV", "Eğitim", "Test", "Yorum"),
    ("Baseline (en sık sınıf)", "0.041", "0.041", "0.041", "Hep Obesity_Type_I tahmini"),
    ("Random Forest", "0.768", "0.990", "0.758", "En iyi; aşırı uyum (fark 0.23)"),
    ("ANN (128,64), α=0.001", "0.721", "0.912", "0.702", "RF'in gerisinde; fark 0.21"),
]
SINIFLANDIRMA_DETAY = [
    ("Model", "Acc (E/T)", "Prec (E/T)", "Rec (E/T)", "F1 (E/T)"),
    ("Baseline", "0.168 / 0.168", "0.024 / 0.024", "0.143 / 0.143", "0.041 / 0.041"),
    ("Random Forest", "0.990 / 0.766", "0.990 / 0.759", "0.990 / 0.761", "0.990 / 0.758"),
    ("ANN (128,64)", "0.913 / 0.713", "0.915 / 0.701", "0.911 / 0.706", "0.912 / 0.702"),
]

# Ödev formatındaki regresyon tablosu – doldurulacak
REGRESYON_TABLO = [
    ("Model", "CV (RMSE)", "MAE", "MSE", "RMSE", "R²", "MAPE (%)", "Yorum"),
    ("Baseline (ortalama)", "26.16", "21.93 / 21.72", "685.2 / 687.3", "26.18 / 26.22", "0.000 / 0.000",
     "28.9 / 28.3", "Herkese ort. 86.8 kg"),
    ("Doğrusal Regresyon", "19.04", "15.40 / 15.37", "361.1 / 376.1", "19.00 / 19.39", "0.473 / 0.453",
     "19.7 / 19.9", "Eksik uyum: E≈T ama ikisi de kötü"),
    ("Random Forest", "10.15", "2.24 / 6.62", "13.4 / 147.4", "3.66 / 12.14", "0.980 / 0.786",
     "3.0 / 8.8", "En iyi; aşırı uyum (RMSE E 3.7 / T 12.1)"),
]
REGRESYON_NOT = ("Hücrelerde <b>eğitim / test</b>. Test RMSE (12.1) CV'den (10.1) yüksek, ama test MAE (6.6) "
                 "CV MAE (6.4) ile neredeyse aynı: fark birkaç çok büyük hatadan (ör. 173 kg → 72 kg tahmini) "
                 "geliyor; RMSE hataların karesini aldığı için bunlara duyarlı.")

KUMELEME_NOTLAR = [
    ("Kullanılan özellikler", "Gender, Age, family_history_with_overweight, FAVC, FCVC, CAEC, CH2O, FAF"),
    ("Ölçekleme", "StandardScaler (sayısal) + OneHotEncoder (kategorik), yalnız eğitime fit"),
    ("Algoritma", "KMeans (n_init=10, random_state=42)"),
    ("Seçilen k ve gerekçesi", "k = 3: silhouette yerel tepe (0.194) ve dirsek bölgesi; yorumlanabilir"),
    ("Kararlılık", "Silhouette eğitim 0.194 / test 0.190; test küme oranları benzer"),
    ("Küme 0 (%19)", "Orta yaşlı (ort. 35), %62 erkek, ailede obezite %94 → en riskli grup"),
    ("Küme 1 (%40)", "Genç kadınlar (%73), sebze tüketimi en yüksek, sık atıştırma en yüksek"),
    ("Küme 2 (%41)", "Genç erkekler (%67), sebze tüketimi en düşük"),
    ("Not", "Ayrışma zayıf (silhouette ≈ 0.19). Type III'ün küme 1'de toplanması sentetik veri etkisi."),
]

# Savunma için kararlar ve gerekçeleri
KARARLAR = [
    ("Neden tekrarlar bölmeden önce silindi?",
     "Aynı satır hem eğitim hem testte olursa model testte ezberlediği satırı görür; test skoru iyimser çıkar."),
    ("Neden Height/Weight sınıflandırmada yok?",
     "Weight regresyon hedefi (ödev gereği yasak). Sınıflar BMI = Weight/Height² ile tanımlı; "
     "ikisi birlikte hedefi neredeyse doğrudan verir."),
    ("Neden ölçekleyici yalnız eğitime fit?",
     "Testin ortalama/std bilgisi eğitime karışırsa test 'görülmemiş veri' olmaktan çıkar. "
     "Pipeline bunu CV'de her fold için de garanti eder."),
    ("Neden Macro F1?",
     "7 sınıfa eşit ağırlık verir; bir sınıfın ihmalini cezalandırır. Baseline'da accuracy 0.17 iken "
     "macro F1 0.04 – farkı açıkça gösterir."),
    ("Neden aykırı değerler silinmedi?",
     "İşaretlenen değerler gerçekçi (55–61 yaş, 1/2/4 öğün, 173 kg). IQR her işareti hata saymaz."),
    ("Neden ondalıklı anket değerleri yuvarlanmadı?",
     "Sıra bilgisi korunuyor; yuvarlamak sentetik dağılımı yapay olarak bozar."),
    ("RF aşırı uyumu için ne yapıldı?",
     "GridSearchCV ile derinlik/yaprak sınırı denendi; fark azaldı ama doğrulama skoru da düştü → "
     "sınır büyük ölçüde veride (boy/kilo yok)."),
    ("Test kümesi ne zaman kullanıldı?",
     "Yalnız son değerlendirmede. Model seçimi ölçütü her zaman CV skoru oldu."),
    ("Height neden regresyonda var, sınıflandırmada yok?",
     "Sınıflandırmada problem 'ölçü olmadan yaşam tarzından tahmin' olarak tanımlandı. Regresyonda boy "
     "hiçbir görevin hedefi değil ve kiloyu tahmin için meşru, kilit bir bilgi."),
    ("Regresyonda neden KFold, StratifiedKFold değil?",
     "Hedef sürekli; stratification sınıf oranlarını korumak içindir. Karıştırmalı KFold kullanıldı."),
    ("Neden birincil ölçüt RMSE?",
     "Kg cinsinden yorumlanabilir ve büyük hataları daha çok cezalandırır (kilo tahmininde 40 kg'lık hata "
     "4 tane 10 kg'lıktan daha ciddidir)."),
    ("Doğrusal Regresyon neden zayıf?",
     "Eğitim ve test hatası aynı ve yüksek → eksik uyum. İlişki doğrusal değil; model fazla basit."),
    ("Kümelemede neden ölçekleme şart?",
     "KMeans Öklid uzaklığı kullanır; ölçeksiz veride yaş (14–61) uzaklığı tek başına belirler, FAF (0–3) etkisiz kalır."),
    ("Neden k = 3?",
     "Silhouette k=3'te yerel tepe, inertia'daki en büyük düşüş 2→3; az ve yorumlanabilir küme."),
    ("Silhouette 0.19 düşük değil mi?",
     "Evet; veride keskin gruplar yok. Bunu gizlemedim; test silhouette'i aynı olduğu için kümeler kararlı."),
    ("Kümelemede hedef kullanıldı mı?",
     "Hayır. Obezite dağılımına yalnız kümeleme bittikten sonra, yorum amacıyla bakıldı."),
    ("Neden tüm özellikler kullanılmadı?",
     "Yorumlanabilir, demografi + beslenme/aktivite çekirdeği seçildi; SMOKE/SCC neredeyse sabit. Duyarlılık "
     "kontrolü: tüm özelliklerle CV F1 0.841 – yani bir miktar performanstan vazgeçildi; sınırlılık olarak yazıldı."),
    ("Test skoru gerçek hayatı yansıtır mı?",
     "Kısmen. Olası orijinal kayıtlarda hata sentetiklerden yüksek; SMOTE kayıtları eğitimdeki komşularına "
     "çok benzediği için skor iyimser olabilir."),
]

SIRADAKI = [
    ("1", "GitHub", "Colab'da açılabilirlik kontrolü (README'deki adımlar)"),
    ("2", "El yazısı rapor", "Öğrenci kendi cümleleriyle yazar; tablo ve şekiller bu belgeden"),
    ("3", "Teslim", "CamScanner → tek PDF, doğru dosya adı, asılları elden teslim"),
    ("4", "Savunma", "Kararlar bölümündeki soruların provası"),
]

SEKILLER = [
    ("figures/aykiri_deger_boxplot.png", "Şekil 1 – Sayısal değişkenlerin kutu grafikleri (IQR)", 16),
    ("figures/siniflandirma_karmasiklik_matrisi.png", "Şekil 2 – Random Forest karmaşıklık matrisi (test)", 12),
    ("figures/regresyon_gercek_tahmin.png", "Şekil 3 – Regresyon: gerçek ve tahmin edilen kilo (test)", 16),
    ("figures/kumeleme_k_secimi.png", "Şekil 4 – Kümeleme: dirsek yöntemi ve silhouette skoru", 16),
    ("figures/kumeleme_pca.png", "Şekil 5 – KMeans (k = 3) kümeleri, PCA ile 2 boyut (eğitim)", 12),
]

# =====================================================================
# BİÇİM – genelde değiştirmeye gerek yok
# =====================================================================
# Türkçe karakterler için TrueType font: Windows'ta Arial, Linux/macOS'ta Arial ya da
# metrik olarak uyumlu Liberation Sans aranır.
FONT_ADAYLARI = [
    (r"C:\Windows\Fonts", ("arial.ttf", "arialbd.ttf", "ariali.ttf")),
    ("/Library/Fonts", ("Arial.ttf", "Arial Bold.ttf", "Arial Italic.ttf")),
    ("/System/Library/Fonts/Supplemental", ("Arial.ttf", "Arial Bold.ttf", "Arial Italic.ttf")),
    ("/usr/share/fonts/truetype/msttcorefonts", ("Arial.ttf", "Arial_Bold.ttf", "Arial_Italic.ttf")),
    ("/usr/share/fonts/truetype/liberation", ("LiberationSans-Regular.ttf", "LiberationSans-Bold.ttf",
                                              "LiberationSans-Italic.ttf")),
]
for _klasor, _dosyalar in FONT_ADAYLARI:
    _yollar = [os.path.join(_klasor, f) for f in _dosyalar]
    if all(os.path.exists(y) for y in _yollar):
        break
else:
    raise FileNotFoundError("Arial veya Liberation Sans bulunamadı; FONT_ADAYLARI listesine bir yol ekleyin.")
pdfmetrics.registerFont(TTFont("Arial", _yollar[0]))
pdfmetrics.registerFont(TTFont("Arial-Bold", _yollar[1]))
pdfmetrics.registerFont(TTFont("Arial-Italic", _yollar[2]))
pdfmetrics.registerFontFamily("Arial", normal="Arial", bold="Arial-Bold", italic="Arial-Italic")

LACIVERT = colors.HexColor("#1F3A5F")
ACIK = colors.HexColor("#EEF2F7")
CIZGI = colors.HexColor("#C9D3DF")
DURUM_RENK = {
    "TAMAM": (colors.HexColor("#D8F0DF"), colors.HexColor("#1E6B34"), "TAMAM"),
    "KISMEN": (colors.HexColor("#FFF1CC"), colors.HexColor("#8A6100"), "KISMEN"),
    "BEKLIYOR": (colors.HexColor("#ECECEC"), colors.HexColor("#555555"), "BEKLİYOR"),
}

S = {
    "baslik": ParagraphStyle("baslik", fontName="Arial-Bold", fontSize=20, leading=24, textColor=LACIVERT),
    "alt": ParagraphStyle("alt", fontName="Arial", fontSize=10.5, leading=14, textColor=colors.HexColor("#444444")),
    "h1": ParagraphStyle("h1", fontName="Arial-Bold", fontSize=14, leading=18, textColor=LACIVERT,
                         spaceBefore=10, spaceAfter=6),
    "h2": ParagraphStyle("h2", fontName="Arial-Bold", fontSize=11.5, leading=15, textColor=LACIVERT,
                         spaceBefore=8, spaceAfter=4),
    "p": ParagraphStyle("p", fontName="Arial", fontSize=9.5, leading=13),
    "cell": ParagraphStyle("cell", fontName="Arial", fontSize=8.8, leading=11.5),
    "cellb": ParagraphStyle("cellb", fontName="Arial-Bold", fontSize=8.8, leading=11.5),
    "head": ParagraphStyle("head", fontName="Arial-Bold", fontSize=8.8, leading=11.5, textColor=colors.white),
    "durum": ParagraphStyle("durum", fontName="Arial-Bold", fontSize=7.8, leading=10, alignment=TA_CENTER),
    "caption": ParagraphStyle("caption", fontName="Arial-Italic", fontSize=8.5, leading=11,
                              alignment=TA_CENTER, textColor=colors.HexColor("#555555")),
}
GENISLIK = A4[0] - 3.6 * cm


def P(t, st="cell"):
    return Paragraph(t, S[st])


def tablo(rows, widths, header=True, durum_col=None, zebra=True):
    data = []
    for i, r in enumerate(rows):
        hucre = []
        for j, v in enumerate(r):
            if header and i == 0:
                hucre.append(P(v, "head"))
            elif durum_col is not None and j == durum_col:
                _, fg, label = DURUM_RENK[v]
                hucre.append(P(f'<font color="#{fg.hexval()[2:]}">{label}</font>', "durum"))
            else:
                hucre.append(P(v))
        data.append(hucre)
    t = Table(data, colWidths=[w * GENISLIK for w in widths], repeatRows=1 if header else 0)
    st = [
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("GRID", (0, 0), (-1, -1), 0.4, CIZGI),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]
    if header:
        st.append(("BACKGROUND", (0, 0), (-1, 0), LACIVERT))
    start = 1 if header else 0
    if zebra:
        for i in range(start, len(rows)):
            if (i - start) % 2 == 1:
                st.append(("BACKGROUND", (0, i), (-1, i), ACIK))
    if durum_col is not None:
        for i in range(start, len(rows)):
            bg, fg, _ = DURUM_RENK[rows[i][durum_col]]
            st.append(("BACKGROUND", (durum_col, i), (durum_col, i), bg))
    t.setStyle(TableStyle(st))
    return t


def ilerleme_ozeti():
    tum = [d for maddeler in ISTEKLER.values() for (_, d, _) in maddeler]
    n = len(tum)
    tamam = tum.count("TAMAM")
    kismen = tum.count("KISMEN")
    return n, tamam, kismen


def sayfa_cerceve(canvas, doc):
    canvas.saveState()
    canvas.setFont("Arial", 8)
    canvas.setFillColor(colors.HexColor("#777777"))
    canvas.drawString(1.8 * cm, 1.2 * cm, "BMM4111 Makine Öğrenmesi – Proje Takip Belgesi")
    canvas.drawRightString(A4[0] - 1.8 * cm, 1.2 * cm, f"Sayfa {doc.page}")
    canvas.setStrokeColor(CIZGI)
    canvas.line(1.8 * cm, 1.5 * cm, A4[0] - 1.8 * cm, 1.5 * cm)
    canvas.restoreState()


def olustur():
    doc = SimpleDocTemplate(CIKTI, pagesize=A4, leftMargin=1.8 * cm, rightMargin=1.8 * cm,
                            topMargin=1.6 * cm, bottomMargin=2 * cm,
                            title="BMM4111 Proje Takip Belgesi", author="BMM4111 Öğrencisi")
    h = []

    # --- Kapak / özet ---
    h.append(P("Proje Takip Belgesi", "baslik"))
    h.append(Spacer(1, 4))
    h.append(P("BMM4111 Makine Öğrenmesi Dönem Ödevi – <b>Bir Veri Kümesi, Üç Problem</b>", "alt"))
    h.append(Spacer(1, 10))
    n, tamam, kismen = ilerleme_ozeti()
    bilgi = [
        ("Veri kümesi", "Estimation of Obesity Levels Based on Eating Habits and Physical Condition"),
        ("Kaynak", "UCI Machine Learning Repository – archive.ics.uci.edu/dataset/544"),
        ("Kod", "ML_PROJE.ipynb (Python, scikit-learn)"),
        ("Son teslim", SON_TESLIM),
        ("Son güncelleme", GUNCELLEME_TARIHI),
        ("Hoca maddeleri", f"{n} maddeden <b>{tamam}</b> tamam, <b>{kismen}</b> kısmen, "
                           f"<b>{n - tamam - kismen}</b> bekliyor"),
    ]
    h.append(tablo([(f"<b>{a}</b>", b) for a, b in bilgi], [0.22, 0.78], header=False, zebra=True))
    h.append(Spacer(1, 6))
    h.append(P("<i>Bu belge yalnız ilerlemeyi takip etmek içindir. Teslim edilecek rapor, ödev kuralı "
               "gereği öğrencinin kendi cümleleriyle el yazısıyla hazırlanır.</i>", "p"))

    h.append(P("1. Genel durum", "h1"))
    h.append(tablo([("Bölüm", "Durum", "Not")] + GENEL_DURUM, [0.36, 0.13, 0.51], durum_col=1))

    # --- Hocanın istekleri ---
    h.append(PageBreak())
    h.append(P("2. Hocanın istekleri – madde madde kontrol listesi", "h1"))
    h.append(P("Ödev belgesindeki her şart, durumu ve projede nerede karşılandığı.", "p"))
    for bolum, maddeler in ISTEKLER.items():
        blok = [P(bolum, "h2"),
                tablo([("Şart", "Durum", "Not / Nerede")] + maddeler, [0.50, 0.12, 0.38], durum_col=1)]
        h.append(KeepTogether(blok))

    # --- Yapılanlar ---
    h.append(PageBreak())
    h.append(P("3. Yapılanlar – sırayla", "h1"))
    rows = [("#", "Adım", "Ne yapıldı / sonuç")]
    rows += [(str(i + 1), f"<b>{a}</b>", b) for i, (a, b) in enumerate(YAPILANLAR)]
    h.append(tablo(rows, [0.05, 0.27, 0.68]))

    h.append(P("Veri tanıma bulguları", "h2"))
    h.append(tablo([("Konu", "Bulgu")] + VERI_TANIMA, [0.27, 0.73]))

    # --- Sonuçlar ---
    h.append(PageBreak())
    h.append(P("4. Sonuçlar", "h1"))
    h.append(P("3.1 Sınıflandırma – özet tablo (Macro F1)", "h2"))
    h.append(tablo(SINIFLANDIRMA_TABLO, [0.25, 0.09, 0.10, 0.09, 0.47]))
    h.append(Spacer(1, 6))
    h.append(P("Tüm metrikler (Eğitim / Test, macro ortalama)", "h2"))
    h.append(tablo(SINIFLANDIRMA_DETAY, [0.20, 0.20, 0.20, 0.20, 0.20]))

    h.append(P("3.2 Regresyon – özet tablo (eğitim / test)", "h2"))
    h.append(tablo(REGRESYON_TABLO, [0.14, 0.08, 0.12, 0.13, 0.12, 0.12, 0.10, 0.19]))
    h.append(Spacer(1, 4))
    h.append(P(REGRESYON_NOT, "p"))

    h.append(P("3.3 Kümeleme", "h2"))
    h.append(tablo([("Konu", "Durum")] + KUMELEME_NOTLAR, [0.27, 0.73]))

    # --- Şekiller ---
    for yol, baslik, genislik_cm in SEKILLER:
        tam = os.path.join(PROJE, yol)
        if os.path.exists(tam):
            img = Image(tam)
            oran = img.imageHeight / img.imageWidth
            img.drawWidth = genislik_cm * cm
            img.drawHeight = genislik_cm * cm * oran
            h.append(KeepTogether([Spacer(1, 8), img, Spacer(1, 3), P(baslik, "caption")]))

    # --- Kararlar ---
    h.append(PageBreak())
    h.append(P("5. Kararlar ve gerekçeleri (savunma notları)", "h1"))
    h.append(tablo([("Soru", "Kısa gerekçe")] + KARARLAR, [0.32, 0.68]))

    # --- Sıradaki ---
    h.append(P("6. Sıradaki adımlar", "h1"))
    h.append(tablo([("#", "Adım", "Yapılacaklar")] + SIRADAKI, [0.05, 0.20, 0.75]))

    doc.build(h, onFirstPage=sayfa_cerceve, onLaterPages=sayfa_cerceve)
    print("Oluşturuldu:", CIKTI)


if __name__ == "__main__":
    olustur()
