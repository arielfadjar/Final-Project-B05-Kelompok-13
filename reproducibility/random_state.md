# Random State dan Konfigurasi Model

## Konfigurasi Model Akhir Sementara

- Algoritma: K-Means
- Jumlah cluster: 7
- Random State: 0
- n_init: 100
- Standardisasi fitur: StandardScaler

## Tujuan Penggunaan Random State

Random State digunakan untuk membantu menjaga konsistensi hasil eksperimen agar proses clustering dapat direproduksi dengan konfigurasi yang sama.

## Catatan

Pada eksperimen robustness, random state juga divariasikan menggunakan nilai 42 sampai 61 untuk menguji kestabilan hasil pengelompokan.
