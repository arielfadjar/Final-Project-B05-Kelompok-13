# Source Code Project B05

Folder ini berisi modul Python yang memisahkan alur utama proyek dari notebook.

## Modul
- `config.py`: lokasi folder, daftar tujuh fitur, dan konfigurasi model final.
- `data_preprocessing.py`: membaca dataset, memvalidasi fitur, dan standardisasi.
- `models.py`: membangun dan melatih K-Means.
- `evaluation.py`: evaluasi clustering, distribusi, dan profil cluster.
- `visualization.py`: visualisasi distribusi cluster.
- `run_pipeline.py`: menjalankan pipeline utama.

## Menjalankan
Pastikan dataset tersedia di `data/cleaned_global_water_consumption.csv`.
Jalankan dari direktori utama repository:

```bash
python -m src.run_pipeline
```

Pipeline ini mereproduksi alur utama preprocessing dan pelatihan model final M6.
Eksperimen tuning, stability, error analysis, dan seluruh tahapan M1-M7 tetap
didokumentasikan pada notebook serta file hasil eksperimen masing-masing.
