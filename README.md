# ML_DonemOdevi – Bir Veri Kümesi, Üç Problem

BMM4111 Makine Öğrenmesi dönem ödevi. Aynı veri kümesinden, hedef değişken değiştirilerek üç problem kurulur:

| Görev | Hedef | Modeller | Test sonucu (seçilen model) |
|---|---|---|---|
| Sınıflandırma | `NObeyesdad` (7 obezite düzeyi) | Baseline, Random Forest, ANN (MLP) | RF Macro F1 = 0.758 (baseline 0.041) |
| Regresyon | `Weight` (kg) | Baseline, Doğrusal Regresyon, Random Forest | RF RMSE = 12.14 kg, R² = 0.786 (baseline RMSE 26.2 kg) |
| Kümeleme | yok | KMeans (k = 3) | Silhouette eğitim 0.194 / test 0.190 |

## Veri kümesi

**Estimation of Obesity Levels Based on Eating Habits and Physical Condition**
UCI Machine Learning Repository, veri kümesi #544:
https://archive.ics.uci.edu/dataset/544/estimation+of+obesity

- 2.111 gözlem × 17 sütun (24 tekrarlı satır silindikten sonra 2.087).
- Lisans: CC BY 4.0.
- Kaynak makale: Palechor, F. M., & de la Hoz Manotas, A. (2019). *Dataset for estimation of obesity levels based on eating habits and physical condition in individuals from Colombia, Peru and Mexico.* Data in Brief, 25, 104344.
- **Sınırlılık:** Verinin yaklaşık %77'si SMOTE ile sentetik olarak üretilmiştir; sonuçların gerçek popülasyona genellenmesi sınırlıdır (notebook'ta ayrıca analiz edilmiştir).

CSV dosyası depoda yer alır: `ObesityDataSet_raw_and_data_sinthetic.csv`.

## Depo yapısı

```
ML_PROJE.ipynb                               # Tüm analiz: veri tanıma, 3 görev, yorumlar
ObesityDataSet_raw_and_data_sinthetic.csv    # Veri kümesi (UCI)
figures/                                     # Notebook'un ürettiği grafikler
requirements.txt                             # Python bağımlılıkları
takip/takip_pdf_olustur.py                   # Proje takip belgesini üreten betik
takip/Proje_Takip.pdf                        # Proje takip belgesi
```

## Çalıştırma

Notebook baştan sona (**Run all**) çalıştırıldığında aynı sonuçları üretir: tüm rastgele işlemlerde `random_state=42` kullanılır. Süre ≈ 1,5–2 dakika.

### Google Colab

1. https://colab.research.google.com → **Dosya → Not defteri yükle** → `ML_PROJE.ipynb`.
   (Depo özel ise Colab'ın **GitHub** sekmesinden "Özel depoları dahil et" ile de açılabilir.)
2. Soldaki **Dosyalar** panelinden `ObesityDataSet_raw_and_data_sinthetic.csv` dosyasını `/content/` klasörüne yükleyin.
3. **Çalışma zamanı → Tümünü çalıştır.**

Colab'da gerekli kütüphaneler hazır gelir; ek kurulum gerekmez.

### Yerel bilgisayar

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

### Takip PDF'i

```bash
python takip/takip_pdf_olustur.py
```

Windows'ta Arial, Linux/macOS'ta Arial ya da Liberation Sans fontunu kullanır.

## Deney tasarımı (özet)

- Tekrarlı satırlar **bölmeden önce** silinir.
- %80 / %20 bölme bir kez yapılır (`stratify=NObeyesdad`), aynı indeksler üç görevde ortaktır.
- Ön işleme (`StandardScaler`, `OneHotEncoder`) `Pipeline` içindedir; yalnız eğitim verisine (CV'de her fold'un eğitim kısmına) fit edilir.
- Model ve hiperparametre seçimi yalnız eğitim kümesinde 5-katlı CV ile yapılır; test kümesi en sonda bir kez kullanılır.
- Bir görevin hedefi diğer görevlerde özellik olarak kullanılmaz; sınıflandırmada `Height` de (BMI sızıntısı) çıkarılır.
