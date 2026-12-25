# Dokumentasi M6 — Model Tuning, Evaluasi, dan Interpretasi

## 1. Tujuan

Tahap M6 dilakukan untuk meningkatkan proses pengembangan model clustering melalui hyperparameter tuning, pengujian stabilitas, pemilihan kandidat model, evaluasi model final, serta interpretasi karakteristik cluster.

## 2. Metode

Algoritma utama yang digunakan adalah K-Means dengan tujuh fitur numerik yang telah melalui proses standardisasi.

Eksperimen yang dilakukan meliputi:
- M6.1: Hyperparameter tuning K-Means.
- M6.2: Pengujian stabilitas model.
- M6.3: Perbandingan dan pemilihan kandidat model.
- M6.4: Pelatihan dan evaluasi model final.
- M6.5: Profil dan interpretasi karakteristik cluster.
- M6.6: Visualisasi profil dan distribusi cluster.
- M6.7: Analisis dan kesimpulan model final.

## 3. Konfigurasi Model Final

Berdasarkan hasil eksperimen M6.4, konfigurasi model final adalah:

| Parameter | Nilai |
|---|---|
| Algoritma | K-Means |
| Jumlah cluster | 9 |
| Init | random |
| N_Init | 50 |
| Max Iter | 300 |
| Random State | 42 |
| Jumlah observasi | 500 |
| Jumlah fitur | 7 |

## 4. Hasil Evaluasi Model

Hasil evaluasi model final:

| Metrik | Hasil |
|---|---:|
| Silhouette Score | 0.112279 |
| Davies-Bouldin Index | 1.754495 |
| Calinski-Harabasz Index | 40.919714 |
| Inertia | 2099.9374 |

Nilai Silhouette Score menunjukkan bahwa pemisahan antar-cluster masih relatif lemah. Oleh sebab itu, hasil clustering perlu ditafsirkan secara hati-hati.

## 5. Interpretasi dan Visualisasi

Profil cluster dianalisis menggunakan rata-rata nilai fitur yang telah distandardisasi. Heatmap digunakan untuk memperlihatkan karakteristik relatif setiap cluster.

Visualisasi yang dihasilkan:
- heatmap_profil_cluster_M6_B05.png
- distribusi_cluster_M6_B05.png

## 6. Keterbatasan

Dataset yang digunakan merupakan data agregat negara dan tahun, bukan data penggunaan air pada tingkat rumah tangga individual.

Selain itu, nilai Silhouette Score yang relatif rendah menunjukkan bahwa pemisahan cluster belum optimal. Hasil pengelompokan merupakan analisis eksploratif berdasarkan kemiripan fitur, bukan klasifikasi dengan label kebenaran.

## 7. Kesimpulan

Tahap M6 menghasilkan model K-Means dengan sembilan cluster berdasarkan proses tuning, pengujian stabilitas, evaluasi, dan interpretasi.

Model tersebut digunakan sebagai model final pada tahap M6. Namun, kualitas pemisahan cluster masih terbatas sehingga hasilnya perlu dipahami dengan mempertimbangkan karakteristik dataset dan keterbatasan metode.

## 8. Reproduksibilitas

Notebook eksperimen tersedia pada folder `notebooks/`, sedangkan hasil evaluasi, visualisasi, tabel, dan model tersimpan pada folder `results/` di repository Project B05.
