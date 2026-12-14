# ML_DonemOdevi – Bir Veri Kümesi, Üç Problem

## ▶️ [Notebook'u Google Colab'da aç](https://colab.research.google.com/github/MuratEfeCamoglu/ML_DonemOdevi/blob/main/ML_PROJE.ipynb)

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MuratEfeCamoglu/ML_DonemOdevi/blob/main/ML_PROJE.ipynb)

> **Colab bağlantısı:** https://colab.research.google.com/github/MuratEfeCamoglu/ML_DonemOdevi/blob/main/ML_PROJE.ipynb
> Açtıktan sonra: **Çalışma zamanı → Tümünü çalıştır** (veri dosyası otomatik indirilir).

---

**Ders:** BMM4111 Makine Öğrenmesi – Dönem Ödevi (Balıkesir Üniversitesi, Bilgisayar Mühendisliği)
**Hazırlayan:** Murat Efe Çamoğlu

Aynı veri kümesinden, hedef değişken değiştirilerek üç problem kurulmuştur:

| Görev | Hedef | Modeller |
|---|---|---|
| Sınıflandırma | `NObeyesdad` (7 obezite düzeyi) | Baseline (en sık sınıf), Random Forest, ANN (MLP) |
| Regresyon | `Weight` (kg) | Baseline (ortalama), Doğrusal Regresyon, Random Forest |
| Kümeleme | yok (gözetimsiz) | KMeans (k dirsek + silhouette ile seçildi) |

Tüm kod ve yorumlar tek bir notebook'tadır: [`ML_PROJE.ipynb`](ML_PROJE.ipynb)

---

## Veri kaynağı

- **Ad:** Estimation of Obesity Levels Based on Eating Habits and Physical Condition
- **Kaynak:** UCI Machine Learning Repository, #544 – https://archive.ics.uci.edu/dataset/544/estimation+of+obesity
- **Lisans:** CC BY 4.0
- **Makale:** Palechor, F. M., & de la Hoz Manotas, A. (2019). Data in Brief, 25, 104344.
- **Boyut:** 2.111 gözlem × 17 sütun (sayısal + kategorik), eksik değer yok.
- **Depodaki dosya:** `ObesityDataSet_raw_and_data_sinthetic.csv` (UCI'den indirildiği hâliyle).

Not: Verinin ≈ %77'si SMOTE ile sentetik üretilmiştir; bu sınırlılık notebook'ta ele alınmıştır.

---

## Çalıştırma

Tüm rastgele işlemlerde `random_state=42` kullanılır; notebook her çalıştırıldığında aynı sonuçları üretir (≈ 2 dakika).

### Google Colab (önerilen)

1. Yukarıdaki **Colab'da aç** bağlantısına tıklayın.
2. **Çalışma zamanı → Tümünü çalıştır.**

Ek adım gerekmez: veri dosyası yoksa ilk kod hücresi onu bu depodan otomatik indirir. Gerekli kütüphaneler Colab'da hazırdır.

### Yerel bilgisayar (Python 3.10+)

```bash
git clone https://github.com/MuratEfeCamoglu/ML_DonemOdevi.git
cd ML_DonemOdevi
pip install -r requirements.txt
jupyter notebook ML_PROJE.ipynb
```

Ardından **Kernel → Restart & Run All**. Grafikler `resimler/` klasörüne yazılır.

---

## Depo yapısı

```
ML_PROJE.ipynb                               # Kod: veri tanıma, sınıflandırma, regresyon, kümeleme
ObesityDataSet_raw_and_data_sinthetic.csv    # Veri kümesi (UCI)
requirements.txt                             # Python bağımlılıkları
resimler/                                    # Notebook'un ürettiği grafikler
```

---

## Deney tasarımı (özet)

- Tekrarlı satırlar bölmeden önce silinir; %80 eğitim / %20 test, `stratify=NObeyesdad`, üç görevde aynı bölme.
- Ön işleme (`StandardScaler`, `OneHotEncoder`) `Pipeline` içinde yalnız eğitim verisine fit edilir.
- Model/hiperparametre seçimi yalnız eğitimde 5-katlı CV ile; test kümesi yalnız son değerlendirmede kullanılır.
- Bir görevin hedefi diğerinde özellik olarak kullanılmaz; sınıflandırmada `Weight` ve `Height` (BMI sızıntısı) çıkarılır.
