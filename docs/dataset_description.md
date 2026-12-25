# Dataset Description — Project B05

## 1. Sumber Dataset

Dataset yang digunakan dalam proyek ini adalah **Global Water Consumption Dataset 2000–2024**.

- **Sumber:** Kaggle
- **URL:** https://www.kaggle.com/datasets/atharvasoundankar/global-water-consumption-dataset-2000-2024
- **Nama file:** `cleaned_global_water_consumption.csv`
- **Format:** CSV

## 2. Karakteristik Dataset

Dataset memiliki karakteristik sebagai berikut:

| Karakteristik | Keterangan |
|---|---|
| Jumlah observasi | 500 baris |
| Jumlah kolom | 10 |
| Jumlah negara | 20 negara |
| Periode data | 2000–2024 |
| Rentang tahun | 25 tahun |
| Missing values | Tidak ditemukan |
| Duplikasi baris | Tidak ditemukan |

Setiap observasi merepresentasikan data penggunaan air berdasarkan negara dan tahun.

## 3. Variabel Dataset

Dataset terdiri dari 10 kolom yang mencakup identitas negara, tahun, konsumsi air, penggunaan air berdasarkan sektor, kondisi curah hujan, dan tingkat kelangkaan air.

Tujuh fitur numerik yang digunakan dalam proses clustering adalah:

1. **Total Water Consumption (Billion Cubic Meters):** Total konsumsi air.
2. **Per Capita Water Use (Liters per Day):** Penggunaan air per kapita per hari.
3. **Agricultural Water Use (%):** Persentase penggunaan air untuk pertanian.
4. **Industrial Water Use (%):** Persentase penggunaan air untuk industri.
5. **Household Water Use (%):** Persentase penggunaan air untuk rumah tangga.
6. **Rainfall Impact (Annual Precipitation in mm):** Indikator curah hujan tahunan.
7. **Groundwater Depletion Rate (%):** Tingkat penurunan cadangan air tanah.

Kolom Country dan Year digunakan sebagai identitas observasi, sedangkan Water Scarcity Level merupakan variabel kategorikal yang tidak dimasukkan sebagai fitur clustering.

## 4. Data Understanding

Berdasarkan pemeriksaan awal dataset, diperoleh beberapa temuan:

1. Dataset mencakup 20 negara selama 25 tahun.
2. Tidak ditemukan missing values pada pemeriksaan awal.
3. Tidak ditemukan baris duplikat.
4. Fitur numerik memiliki rentang dan skala yang berbeda.
5. Penggunaan air mencakup sektor pertanian, industri, dan rumah tangga.

Rata-rata penggunaan air berdasarkan sektor adalah:

| Sektor | Rata-rata |
|---|---:|
| Pertanian | 50,181% |
| Industri | 27,793% |
| Rumah Tangga | 24,833% |

Berdasarkan nilai rata-rata tersebut, sektor pertanian memiliki persentase penggunaan air terbesar dalam dataset.

## 5. Preprocessing Dataset

Tahapan preprocessing yang dilakukan meliputi:

1. Memeriksa struktur dan tipe data.
2. Memeriksa missing values dan duplikasi.
3. Memilih tujuh fitur numerik untuk clustering.
4. Memastikan fitur numerik dapat diproses sebagai nilai numerik.
5. Melakukan standardisasi menggunakan StandardScaler.

Standardisasi dilakukan agar perbedaan skala antarfitur tidak mendominasi proses perhitungan jarak pada algoritma K-Means.

## 6. Keterbatasan Dataset

Dataset memiliki keterbatasan yang perlu diperhatikan:

1. Data merupakan agregat berdasarkan negara dan tahun, bukan data individual rumah tangga.
2. Dataset hanya mencakup 20 negara.
3. Hasil clustering menggambarkan kemiripan observasi negara-tahun berdasarkan fitur yang digunakan.
4. Hasil tidak dapat langsung digeneralisasikan sebagai pola penggunaan air setiap rumah tangga.

Oleh karena itu, interpretasi hasil clustering harus mempertimbangkan karakteristik dan cakupan dataset.
