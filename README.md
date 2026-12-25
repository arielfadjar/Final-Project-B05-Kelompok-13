# Project B05 – Pola Penggunaan Air Rumah Tangga

## 1. Identitas Proyek

- Project ID:B05
- Kelompok:13
- Mata Kuliah:Machine Learning
- Tahun:2026

### Anggota Kelompok

1. 231112216 – Aldi Pebrian Simatupang
2. 231112756 – Ariel Fadjar
3. 231112162 – Luthfi Aulia Tarswa

---

## 2. Deskripsi Proyek

Proyek ini membahas analisis pola penggunaan air berdasarkan data konsumsi air dari berbagai negara selama periode 2000–2024.

Tujuan proyek adalah mengidentifikasi kelompok atau pola penggunaan air berdasarkan beberapa variabel, seperti total konsumsi air, penggunaan air per kapita, penggunaan air pada sektor pertanian, industri, dan rumah tangga, curah hujan, serta tingkat penurunan air tanah.

Metode yang digunakan adalah pendekatan **Unsupervised Learning** dengan teknik clustering untuk mengelompokkan observasi berdasarkan kemiripan karakteristik penggunaan air.

Dataset yang digunakan merupakan data agregat tingkat negara dan tahun, bukan data penggunaan air dari masing-masing rumah tangga atau individu. Oleh karena itu, hasil analisis menggambarkan pola penggunaan air pada tingkat negara dan tahun pengamatan.

## 3. Dataset

Dataset yang digunakan berasal dari Kaggle:

**Global Water Consumption Dataset (2000–2024)**

- **Sumber:** https://www.kaggle.com/datasets/atharvasoundankar/global-water-consumption-dataset-2000-2024
- **Nama file:** `cleaned_global_water_consumption.csv`
- **Jumlah observasi:** 500 baris
- **Jumlah negara:** 20 negara
- **Periode:** 2000–2024
- **Jumlah kolom:** 10 kolom

### Fitur yang Digunakan

Terdapat tujuh variabel numerik yang digunakan sebagai fitur clustering:

1. Total Water Consumption (Billion Cubic Meters)
2. Per Capita Water Use (Liters per Day)
3. Agricultural Water Use (%)
4. Industrial Water Use (%)
5. Household Water Use (%)
6. Rainfall Impact (Annual Precipitation in mm)
7. Groundwater Depletion Rate (%)

Kolom Country dan Year digunakan sebagai informasi identitas pengamatan, sedangkan Water Scarcity Level tidak digunakan sebagai fitur clustering.

## 4. Metode dan Tahapan Penelitian

Tahapan analisis Machine Learning dalam proyek ini meliputi:

1. **Data Understanding:** Memahami karakteristik dataset, jumlah data, tipe variabel, dan distribusi data.
2. **Exploratory Data Analysis (EDA):** Melakukan analisis eksplorasi untuk memahami karakteristik dan pola penggunaan air.
3. **Data Preprocessing:** Memilih fitur numerik, memeriksa missing values dan data duplikat, serta melakukan standardisasi menggunakan StandardScaler.
4. **Model Development:** Menerapkan algoritma clustering K-Means dan Agglomerative Clustering.
5. **Model Experimentation:** Menguji jumlah cluster, parameter model, dan transformasi fitur.
6. **Model Evaluation:** Mengevaluasi hasil clustering menggunakan Silhouette Score dan Adjusted Rand Index (ARI) untuk analisis kestabilan pengelompokan.
7. **Model Interpretation:** Menganalisis karakteristik setiap cluster dan hasil visualisasi menggunakan PCA.
8. **Robustness Analysis:** Menguji kestabilan hasil clustering melalui beberapa percobaan pengambilan sampel.

## 5. Hasil Eksperimen Sementara

Berdasarkan eksperimen yang telah dilakukan, diperoleh hasil utama sebagai berikut:

| Komponen | Hasil |
|---|---:|
| Algoritma akhir sementara | K-Means |
| Jumlah cluster | 7 |
| Jumlah observasi | 500 |
| Jumlah fitur | 7 |
| Random State | 0 |
| n_init | 100 |
| Silhouette Score | 0.1114 |
| Inertia | 2275.4332 |
| Observasi dengan Silhouette negatif | 18 (3,6%) |

### Perbandingan Algoritma

| Algoritma | Silhouette Score |
|---|---:|
| K-Means | 0.1103 |
| Agglomerative Clustering | 0.0693 |

Hasil eksperimen menunjukkan bahwa K-Means menghasilkan Silhouette Score lebih tinggi dibandingkan Agglomerative Clustering pada pengujian tersebut.

### Analisis Kestabilan

Pada pengujian robustness sebanyak 20 percobaan dengan pengambilan sampel 80%, diperoleh:

- Rata-rata Silhouette Score: 0.1110
- Standar deviasi Silhouette Score: 0.0022
- Rata-rata ARI: 0.4029
- Standar deviasi ARI: 0.0808

Silhouette Score menunjukkan kualitas pemisahan cluster, sedangkan ARI digunakan untuk mengukur kesesuaian hasil pengelompokan antarpercobaan, bukan sebagai akurasi klasifikasi.

**Catatan:** Nilai Silhouette Score menunjukkan bahwa pemisahan antarcluster masih relatif lemah. Oleh karena itu, hasil clustering perlu diinterpretasikan secara hati-hati dan tidak dianggap sebagai pengelompokan yang sepenuhnya terpisah.


## 6. Struktur Repository

Repository ini dikembangkan untuk menyimpan dataset, notebook, dokumentasi proyek, eksperimen machine learning, model final, hasil evaluasi, visualisasi, source code, dan laporan Project B05.

```text
Final-Project-B05-Kelompok-13/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── cleaned_global_water_consumption.csv
│   └── README.md
│
├── docs/
│   ├── dataset_description.md
│   ├── problem_formulation.md
│   ├── project_overview.md
│   └── references.md
│
├── experiments/
│   ├── baseline/
│   ├── candidate_models/
│   ├── feature_experiments/
│   ├── hyperparameter_tuning/
│   └── model_comparison/
│
├── models/
│   ├── model_config.json
│   └── final_model/
│
├── notebooks/
│   ├── Notebook UTS Kelompok 13.ipynb
│   └── Notebook_Final_Project_Kelompok_13.ipynb
│
├── reports/
│   ├── M1-M5/
│   ├── M6/
│   ├── M7/
│   └── final_report/
│
├── reproducibility/
│   ├── environment.txt
│   ├── experiment_config.json
│   ├── random_state.md
│   └── run_instructions.md
│
├── results/
│   ├── evaluation/
│   ├── figures/
│   └── tables/
│
└── src/
    ├── __init__.py
    ├── config.py
    ├── data_preprocessing.py
    ├── evaluation.py
    ├── models.py
    ├── run_pipeline.py
    ├── visualization.py
    └── README.md
```

### Penjelasan Struktur Folder

| Folder/File | Keterangan |
|---|---|
| `data/` | Menyimpan dataset yang digunakan dalam proyek. |
| `docs/` | Dokumentasi masalah, dataset, dan referensi. |
| `experiments/` | Menyimpan dokumentasi eksperimen baseline, kandidat model, fitur, tuning, dan perbandingan model. |
| `models/` | Menyimpan konfigurasi dan model machine learning final. |
| `notebooks/` | Menyimpan notebook UTS dan notebook final project. |
| `reports/` | Menyimpan dokumentasi laporan setiap milestone dan laporan akhir. |
| `reproducibility/` | Menyimpan konfigurasi lingkungan, random state, dan petunjuk menjalankan ulang proyek. |
| `results/evaluation/` | Menyimpan hasil evaluasi dan artefak model. |
| `results/figures/` | Menyimpan grafik dan visualisasi hasil eksperimen. |
| `results/tables/` | Menyimpan tabel hasil clustering dan analisis. |
| `src/` | Menyimpan source code untuk preprocessing, pemodelan, evaluasi, dan visualisasi. |
| `requirements.txt` | Daftar pustaka Python yang diperlukan. |
| `.gitignore` | Mengatur file dan folder yang tidak perlu dimasukkan ke Git. |


## 7. Persiapan dan Instalasi

Proyek ini dapat dijalankan menggunakan:

- Visual Studio Code dengan ekstensi Python dan Jupyter.
- Google Colab.

Pastikan Python sudah terinstal pada komputer.

Instal seluruh library yang dibutuhkan menggunakan perintah:

```bash
pip install -r requirements.txt
```

Jika belum menggunakan file requirements.txt, library dapat diinstal dengan:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn openpyxl jupyter ipykernel
```

## 8. Petunjuk Menjalankan Notebook

1. Unduh dataset dari tautan Kaggle pada bagian Dataset.
2. Siapkan file `cleaned_global_water_consumption.csv`.
3. Buka repository proyek melalui Visual Studio Code.
4. Buka notebook yang terdapat pada folder `notebooks`.
5. Pastikan path dataset pada bagian pembacaan data sudah sesuai dengan lokasi file CSV.
6. Pastikan seluruh library yang dibutuhkan sudah terinstal.
7. Jalankan seluruh cell notebook secara berurutan dari awal hingga akhir.
8. Periksa hasil eksperimen, tabel, dan visualisasi yang dihasilkan.

## 9. Reproducibility

Untuk membantu proses reproduksi eksperimen, proyek ini menggunakan konfigurasi parameter yang dicatat dalam notebook, termasuk:

- Algoritma: K-Means.
- Jumlah cluster: 7.
- Random State: 0.
- n_init: 100.
- StandardScaler untuk standardisasi fitur.

Hasil eksperimen dapat sedikit berbeda apabila konfigurasi, versi library, atau lingkungan eksekusi berubah.

## 10. Keterbatasan Proyek

Beberapa keterbatasan dalam proyek ini adalah:

1. Dataset merupakan data agregat tingkat negara dan tahun, bukan data penggunaan air setiap rumah tangga.
2. Nilai Silhouette Score menunjukkan pemisahan cluster yang masih relatif lemah.
3. Hasil clustering bergantung pada fitur dan parameter yang digunakan.
4. Interpretasi cluster hanya menggambarkan pola berdasarkan variabel yang tersedia dalam dataset.
5. Hasil analisis tidak dapat secara langsung digunakan untuk menyimpulkan perilaku penggunaan air setiap individu atau rumah tangga.

## 11. Kesimpulan 

Proyek ini menerapkan pendekatan Unsupervised Learning untuk menganalisis pola penggunaan air berdasarkan data dari 20 negara selama periode 2000–2024.

Berdasarkan eksperimen sementara, K-Means dengan tujuh cluster menghasilkan Silhouette Score sebesar 0.1114. Hasil tersebut menunjukkan bahwa masih terdapat keterbatasan dalam pemisahan cluster.

Eksperimen dan evaluasi lanjutan diperlukan untuk memperkuat pemilihan model, interpretasi hasil, serta analisis keterbatasan sebelum laporan akhir diselesaikan.

---

**Repository GitHub:**  
https://github.com/arielfadjar/UTS-Kelompok-13
