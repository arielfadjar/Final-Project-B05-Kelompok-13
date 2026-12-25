# Project Overview — B05

## 1. Identitas Proyek

- **Project ID:** B05
- **Judul Proyek:** Pola Penggunaan Air Rumah Tangga
- **Mata Kuliah:** Machine Learning (IF2116)
- **Kelompok:** 13
- **Tahun:** 2026

### Anggota Kelompok

1. Aldi Pebrian Simatupang — 231112216
2. Ariel Fadjar — 231112756
3. Luthfi Aulia — 231112162

## 2. Latar Belakang

Air merupakan sumber daya penting yang digunakan dalam berbagai sektor kehidupan, seperti pertanian, industri, dan rumah tangga. Pola penggunaan air dapat berbeda berdasarkan karakteristik wilayah, jumlah konsumsi, curah hujan, serta kondisi sumber daya air.

Proyek ini dilakukan untuk mengeksplorasi pola penggunaan air dengan menerapkan metode Machine Learning, khususnya clustering, sehingga data dapat dikelompokkan berdasarkan kemiripan karakteristiknya.

## 3. Tujuan Proyek

Tujuan proyek ini adalah:

1. Memahami karakteristik dataset penggunaan air.
2. Melakukan eksplorasi dan preprocessing data.
3. Menerapkan algoritma clustering untuk mengelompokkan observasi.
4. Membandingkan dan mengevaluasi kandidat model.
5. Melakukan tuning hyperparameter dan pengujian stabilitas model.
6. Menginterpretasikan karakteristik setiap cluster.
7. Menganalisis keterbatasan hasil clustering.

## 4. Metode yang Digunakan

Algoritma utama yang digunakan adalah **K-Means Clustering**.

Tahapan proyek meliputi:

1. Data Understanding dan Exploratory Data Analysis.
2. Data Preprocessing.
3. Feature Engineering dan Feature Selection.
4. Baseline Model.
5. Candidate Model Comparison.
6. Advanced Experiments.
7. Hyperparameter Tuning.
8. Model Stability Testing.
9. Final Model Evaluation.
10. Cluster Interpretation dan Error Analysis.

## 5. Dataset

Dataset yang digunakan adalah **Global Water Consumption Dataset 2000–2024** dari Kaggle.

- Jumlah observasi: 500 baris.
- Jumlah negara: 20 negara.
- Periode: 2000–2024.
- Jumlah kolom: 10.
- Fitur numerik untuk clustering: 7.

Dataset memiliki karakteristik agregat berdasarkan negara dan tahun. Oleh karena itu, hasil clustering tidak dapat langsung dianggap sebagai gambaran perilaku penggunaan air pada setiap rumah tangga secara individual.

## 6. Hasil Pengembangan Model

Eksperimen akhir pada tahap M6 menghasilkan model K-Means dengan konfigurasi:

- Jumlah cluster: 9.
- Jumlah observasi: 500.
- Jumlah fitur: 7.
- Silhouette Score: 0.112279.
- Davies-Bouldin Index: 1.754495.
- Random State: 42.

Hasil evaluasi menunjukkan bahwa pemisahan cluster masih relatif lemah. Model digunakan untuk eksplorasi pola dan karakteristik data, bukan sebagai model prediksi.

## 7. Struktur Proyek

Repositori ini menyimpan notebook, dokumentasi, dataset, hasil eksperimen, visualisasi, model, dan laporan akhir Project B05.

## 8. Repositori

GitHub: https://github.com/arielfadjar/UTS-Kelompok-13
