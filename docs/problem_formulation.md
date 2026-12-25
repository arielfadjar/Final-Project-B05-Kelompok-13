# Problem Formulation — Project B05

## 1. Latar Belakang Masalah

Penggunaan air merupakan salah satu aspek penting dalam kehidupan manusia dan aktivitas ekonomi. Air digunakan untuk berbagai kebutuhan, seperti pertanian, industri, dan rumah tangga. Setiap negara memiliki karakteristik penggunaan air yang berbeda berdasarkan jumlah konsumsi, penggunaan per kapita, curah hujan, serta kondisi sumber daya air.

Data penggunaan air memiliki beberapa variabel yang dapat dianalisis untuk menemukan pola kemiripan antarobservasi. Oleh karena itu, diperlukan pendekatan Machine Learning yang dapat mengelompokkan data berdasarkan karakteristiknya tanpa menggunakan label kelas sebagai target prediksi.

Pada proyek ini digunakan metode clustering untuk mengeksplorasi pola penggunaan air berdasarkan data negara dan tahun.

## 2. Identifikasi Masalah

Permasalahan yang diidentifikasi dalam proyek ini adalah:

1. Data penggunaan air memiliki beberapa variabel dengan skala dan karakteristik yang berbeda.
2. Belum diketahui pola pengelompokan observasi berdasarkan karakteristik penggunaan air.
3. Diperlukan evaluasi untuk menentukan konfigurasi clustering yang sesuai.
4. Hasil clustering perlu dianalisis agar karakteristik setiap kelompok dapat dipahami.
5. Kualitas pemisahan cluster dan keterbatasan dataset perlu diperhatikan dalam interpretasi hasil.

## 3. Rumusan Masalah

Rumusan masalah dalam proyek ini adalah:

1. Bagaimana karakteristik dataset penggunaan air berdasarkan negara dan tahun?
2. Bagaimana penerapan preprocessing dan standardisasi terhadap fitur numerik?
3. Bagaimana algoritma K-Means mengelompokkan observasi berdasarkan karakteristik penggunaan air?
4. Bagaimana menentukan jumlah cluster dan konfigurasi model yang sesuai?
5. Bagaimana kualitas hasil clustering berdasarkan metrik evaluasi internal?
6. Bagaimana karakteristik setiap cluster berdasarkan fitur yang digunakan?
7. Apa saja keterbatasan model dan dataset dalam menjelaskan pola penggunaan air?

## 4. Tujuan Penelitian

Tujuan proyek ini adalah:

1. Memahami karakteristik dataset penggunaan air.
2. Melakukan preprocessing dan standardisasi fitur.
3. Menerapkan algoritma K-Means Clustering.
4. Melakukan eksperimen terhadap kandidat model dan hyperparameter.
5. Mengevaluasi kualitas dan stabilitas hasil clustering.
6. Menginterpretasikan karakteristik setiap cluster.
7. Mengidentifikasi keterbatasan hasil eksperimen.

## 5. Pendekatan Penyelesaian

Pendekatan yang digunakan adalah unsupervised learning dengan algoritma K-Means Clustering.

Tahapan penyelesaian meliputi:

1. Memahami dataset dan melakukan Exploratory Data Analysis.
2. Memilih tujuh fitur numerik yang digunakan dalam clustering.
3. Melakukan pemeriksaan data dan standardisasi menggunakan StandardScaler.
4. Membangun baseline model dan membandingkan kandidat model.
5. Melakukan eksperimen feature engineering dan hyperparameter tuning.
6. Menguji stabilitas model menggunakan beberapa pengulangan.
7. Mengevaluasi model menggunakan Silhouette Score, Davies-Bouldin Index, Calinski-Harabasz Index, dan inertia.
8. Melakukan interpretasi cluster dan analisis keterbatasan.

## 6. Batasan Proyek

Batasan dalam proyek ini adalah:

1. Dataset mencakup 20 negara selama periode 2000–2024 dengan total 500 observasi.
2. Data merupakan data agregat berdasarkan negara dan tahun, bukan data penggunaan air dari setiap rumah tangga secara individual.
3. Clustering menggunakan tujuh fitur numerik yang telah dipilih.
4. Algoritma utama yang digunakan adalah K-Means Clustering.
5. Evaluasi menggunakan metrik internal clustering karena tidak tersedia label ground truth untuk menentukan ketepatan cluster.
6. Hasil clustering digunakan untuk eksplorasi pola data dan tidak dimaksudkan sebagai prediksi penggunaan air individual.
