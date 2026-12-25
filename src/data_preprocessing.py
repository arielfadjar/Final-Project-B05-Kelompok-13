import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

from .config import FEATURES


def load_dataset(path):
    """Membaca dataset CSV dan memvalidasi kolom fitur."""
    df = pd.read_csv(path)
    missing = [col for col in FEATURES if col not in df.columns]
    if missing:
        raise ValueError(f"Kolom fitur tidak ditemukan: {missing}")
    return df


def prepare_features(df):
    """
    Memilih tujuh fitur numerik, menghapus baris tidak valid,
    lalu melakukan standardisasi menggunakan StandardScaler.
    """
    X = df[FEATURES].apply(pd.to_numeric, errors="coerce")
    valid = X.notna().all(axis=1) & np.isfinite(X).all(axis=1)
    X = X.loc[valid].copy()
    df_valid = df.loc[valid].copy()

    if X.empty:
        raise ValueError("Tidak ada baris valid setelah preprocessing.")

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return df_valid, X, X_scaled, scaler
