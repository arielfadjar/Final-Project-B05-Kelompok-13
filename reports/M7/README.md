# Dokumentasi M7 — Evaluasi Akhir dan Kesimpulan Model

## 1. Tujuan

Tahap M7 bertujuan melakukan evaluasi akhir terhadap model clustering Project B05, menginterpretasikan karakteristik cluster, menganalisis keterbatasan model, dan menyusun kesimpulan hasil eksperimen.

## 2. Model yang Dievaluasi

Model yang digunakan adalah K-Means Clustering dengan konfigurasi hasil pengembangan pada tahap M6.

- Jumlah observasi: 500
- Jumlah fitur numerik: 7
- Jumlah cluster: 9
- Silhouette Score: 0,1123
- Algoritma: K-Means

## 3. Evaluasi dan Interpretasi

Evaluasi dilakukan melalui distribusi cluster dan profil karakteristik setiap cluster berdasarkan tujuh fitur numerik.

Hasil menunjukkan bahwa model membentuk sembilan cluster dengan jumlah observasi yang relatif tersebar. Interpretasi karakteristik dilakukan berdasarkan nilai fitur yang telah distandardisasi.

## 4. Analisis Keterbatasan

Beberapa keterbatasan yang ditemukan:

1. Nilai Silhouette Score menunjukkan pemisahan cluster masih lemah.
2. Hasil clustering dipengaruhi pemilihan jumlah cluster dan konfigurasi model.
3. Dataset terdiri dari data agregat negara dan tahun, bukan data rumah tangga individual.
4. Karakteristik cluster menunjukkan pola relatif dan tidak membuktikan hubungan sebab-akibat.

## 5. Kesimpulan

Model K-Means final menghasilkan sembilan cluster dari 500 observasi menggunakan tujuh fitur numerik. Model dapat digunakan untuk mengeksplorasi pola penggunaan air, tetapi kualitas pemisahan cluster masih terbatas.

Hasil penelitian perlu diinterpretasikan sesuai karakteristik dataset yang bersifat agregat negara dan tahun.

## 6. File Hasil

Hasil eksperimen M7 disimpan pada folder `results/evaluation/`, meliputi:

- `rekap_evaluasi_akhir_M7_B05.csv`
- `interpretasi_cluster_M7_B05.csv`
- `analisis_keterbatasan_M7_B05.csv`
- `kesimpulan_akhir_M7_B05.csv`

Visualisasi dan hasil eksperimen M6 tersedia pada folder `results/figures/` dan `results/tables/`.
