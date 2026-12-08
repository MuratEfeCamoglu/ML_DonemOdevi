# ML_DonemOdevi – Bir Veri Kümesi, Üç Problem

**Ders:** BMM4111 Makine Öğrenmesi – Dönem Ödevi
**Hazırlayan:** Murat Efe Çamoğlu

Aynı veri kümesinden, hedef değişken değiştirilerek üç ayrı problem kurulmuştur: **sınıflandırma**, **regresyon** ve **kümeleme**. Tüm analiz, yorumlarıyla birlikte tek bir notebook'tadır: [`ML_PROJE.ipynb`](ML_PROJE.ipynb).

Colab'da açmak için:
https://colab.research.google.com/github/MuratEfeCamoglu/ML_DonemOdevi/blob/main/ML_PROJE.ipynb

---

## 1. Veri kümesi

| | |
|---|---|
| **Ad** | Estimation of Obesity Levels Based on Eating Habits and Physical Condition |
| **Kaynak** | UCI Machine Learning Repository, veri kümesi #544 – https://archive.ics.uci.edu/dataset/544/estimation+of+obesity |
| **Lisans** | CC BY 4.0 |
| **Makale** | Palechor, F. M., & de la Hoz Manotas, A. (2019). *Dataset for estimation of obesity levels based on eating habits and physical condition in individuals from Colombia, Peru and Mexico.* Data in Brief, 25, 104344. |
| **Boyut** | 2.111 gözlem × 17 sütun; 24 tekrarlı satır silindikten sonra 2.087 |
| **Eksik değer** | Yok |
| **Depodaki dosya** | `ObesityDataSet_raw_and_data_sinthetic.csv` (UCI'den indirildiği hâliyle, değiştirilmeden) |

**Sınırlılık:** Verinin yaklaşık %77'si SMOTE ile sentetik olarak üretilmiştir; yalnız ≈ %23'ü gerçek anket yanıtıdır. Sonuçların gerçek popülasyona genellenmesi bu nedenle sınırlıdır (notebook'ta ayrıca analiz edilmiştir).

---

## 2. Problemler ve sonuçlar

Bölme: %80 eğitim (1.669) / %20 test (418), `stratify=NObeyesdad`, `random_state=42`. Model seçimi yalnız eğitim kümesinde 5-katlı CV ile yapılmış, test kümesi en sonda bir kez kullanılmıştır.

### 2.1 Sınıflandırma – hedef `NObeyesdad` (7 obezite düzeyi)

| Model | CV Macro F1 | Eğitim Macro F1 | Test Macro F1 | Test Accuracy |
|---|---|---|---|---|
| Baseline (en sık sınıf) | 0.041 | 0.041 | 0.041 | 0.168 |
| **Random Forest** (seçilen) | **0.768** | 0.990 | **0.758** | **0.766** |
| ANN – MLP (128, 64) | 0.721 | 0.912 | 0.702 | 0.713 |

- Sınıflar dengeli olduğu hâlde 7 sınıfa eşit ağırlık vermek için **macro F1** ana metrik seçilmiştir.
- Test hatalarının %55'i komşu obezite düzeyine yapılmıştır; en zor sınıflar `Normal_Weight` ve `Overweight_Level_I`.
- `Height` özelliği çıkarılmıştır: `Weight` ile birlikte BMI'yı, dolayısıyla hedefi doğrudan verir (sızıntı).

### 2.2 Regresyon – hedef `Weight` (kg)

| Model | CV RMSE | Test MAE | Test RMSE | Test R² | Test MAPE |
|---|---|---|---|---|---|
| Baseline (ortalama) | 26.16 | 21.72 | 26.22 | 0.000 | %28.3 |
| Doğrusal Regresyon | 19.05 | 15.38 | 19.39 | 0.453 | %19.9 |
| **Random Forest** (seçilen) | **10.15** | **6.62** | **12.14** | **0.786** | **%8.8** |

- `NObeyesdad` özellik olarak kullanılmamıştır: kilodan (BMI'dan) türetildiği için hedefi ele verir. `Height` burada kullanılır; boy, kiloyu belirleyen meşru bir girdidir.
- Random Forest eğitimde RMSE 3.66 ile aşırı uyum gösterir; Doğrusal Regresyon eksik uyumludur.

### 2.3 Kümeleme – hedef yok

| Algoritma | k | Silhouette (eğitim) | Silhouette (test) |
|---|---|---|---|
| KMeans | 3 | 0.194 | 0.190 |

- k, dirsek yöntemi ve silhouette skoruyla (k = 2…10) seçilmiştir.
- Kümeler: (0) daha yaşlı, ağırlıklı erkek ve ailede obezite oranı yüksek grup; (1) genç, kadın ağırlıklı, sebze tüketimi yüksek grup; (2) genç, erkek ağırlıklı, sebze tüketimi düşük grup.
- Silhouette ≈ 0.19: kümeler belirgin biçimde ayrışmaz; PCA grafiğinde de örtüşme görülür.

---

## 3. Depo yapısı

```
ML_PROJE.ipynb                               # Tüm analiz: veri tanıma, 3 görev, yorumlar
ObesityDataSet_raw_and_data_sinthetic.csv    # Veri kümesi (UCI)
requirements.txt                             # Python bağımlılıkları
figures/                                     # Notebook'un ürettiği grafikler
  ├─ aykiri_deger_boxplot.png
  ├─ siniflandirma_karmasiklik_matrisi.png
  ├─ regresyon_gercek_tahmin.png
  ├─ kumeleme_k_secimi.png
  └─ kumeleme_pca.png
rapor/
  ├─ Rapor.pdf                               # Proje raporu (PDF)
  └─ Rapor.md                                # Proje raporu (metin)
takip/
  ├─ takip_pdf_olustur.py                    # Proje takip belgesini üreten betik
  └─ Proje_Takip.pdf                         # Proje takip belgesi
```

---

## 4. Çalıştırma

Notebook baştan sona (**Run all**) çalıştırıldığında aynı sonuçları üretir: tüm rastgele işlemlerde `random_state=42` kullanılır. Süre ≈ 1,5–2 dakika.

### 4.1 Google Colab

1. Yukarıdaki Colab bağlantısını açın (ya da Colab'da **Dosya → Not defteri aç → GitHub** sekmesine `MuratEfeCamoglu/ML_DonemOdevi` yazın).
2. Veri dosyasını Colab'a almak için **iki yoldan biri**:
   - Soldaki **Dosyalar** panelinden `ObesityDataSet_raw_and_data_sinthetic.csv` dosyasını `/content/` klasörüne yükleyin, **veya**
   - ilk hücreden önce yeni bir hücre açıp şunu çalıştırın:
     ```python
     !git clone https://github.com/MuratEfeCamoglu/ML_DonemOdevi.git
     %cd ML_DonemOdevi
     ```
3. **Çalışma zamanı → Tümünü çalıştır.**

Colab'da gerekli kütüphaneler hazır gelir; ek kurulum gerekmez.

### 4.2 Yerel bilgisayar

Python 3.10+ gerekir.

```bash
git clone https://github.com/MuratEfeCamoglu/ML_DonemOdevi.git
cd ML_DonemOdevi
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook ML_PROJE.ipynb    # ardından: Kernel → Restart & Run All
```

Notebook'u komut satırından çalıştırmak için:

```bash
jupyter nbconvert --to notebook --execute --inplace ML_PROJE.ipynb
```

Grafikler `figures/` klasörüne yeniden yazılır.

### 4.3 Takip PDF'i

```bash
python takip/takip_pdf_olustur.py
```

Windows'ta Arial, Linux/macOS'ta Arial ya da Liberation Sans fontunu kullanır.

---

## 5. Deney tasarımı ve veri sızıntısı önlemleri

- Tekrarlı satırlar **bölmeden önce** silinir; aynı kayıt hem eğitimde hem testte bulunamaz.
- %80 / %20 bölme bir kez yapılır; aynı indeksler üç görevde ortaktır.
- Ön işleme (`StandardScaler`, `OneHotEncoder`) `Pipeline` içindedir; yalnız eğitim verisine (CV'de her fold'un eğitim kısmına) fit edilir.
- Model ve hiperparametre seçimi (`GridSearchCV`) yalnız eğitim kümesinde 5-katlı CV ile yapılır; test kümesi en sonda bir kez kullanılır.
- Bir görevin hedefi diğer görevlerde özellik olarak kullanılmaz; sınıflandırmada `Height` de (BMI sızıntısı) çıkarılır.
- Tüm rastgele işlemlerde `random_state=42`.

## 6. Sınırlılıklar

- Verinin ≈ %77'si sentetiktir; özellikle `Obesity_Type_III` sınıfı neredeyse tamamen sentetik ve tek tiptir (%99,7 kadın, FCVC = 3), bu sınıfın yüksek skoru yapaydır.
- Yorumlanabilirlik için 8 özellik seçilmiştir. Eğitim kümesinde CV ile yapılan duyarlılık kontrolünde tüm özelliklerle sınıflandırma Macro F1 0.768 → 0.841, regresyon RMSE 10.15 → 8.53 kg olmaktadır; yani dışarıda bırakılan özelliklerde de bilgi vardır.
- Regresyonda gerçek kayıt olduğu tahmin edilen test gözlemlerinde hata (MAE 9.9 kg) sentetik olanlardan (MAE 5.5 kg) belirgin biçimde yüksektir.
