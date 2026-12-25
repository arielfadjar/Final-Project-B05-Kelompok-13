import joblib

from .config import (
    DATA_FILE, TABLES_DIR, EVALUATION_DIR, FIGURES_DIR,
    FEATURES, FINAL_MODEL_CONFIG,
)
from .data_preprocessing import load_dataset, prepare_features
from .models import fit_final_model
from .evaluation import evaluate_clustering, cluster_distribution, cluster_profile
from .visualization import save_cluster_distribution


def main():
    for folder in (TABLES_DIR, EVALUATION_DIR, FIGURES_DIR):
        folder.mkdir(parents=True, exist_ok=True)

    df = load_dataset(DATA_FILE)
    df_valid, X, X_scaled, scaler = prepare_features(df)

    model, labels = fit_final_model(X_scaled, FINAL_MODEL_CONFIG)

    # Hasil cluster dilengkapi kolom identitas bila tersedia.
    identity_cols = [col for col in ("Country", "Year") if col in df_valid.columns]
    clustered = df_valid[identity_cols].reset_index(drop=True).copy()
    clustered["Cluster_M6"] = labels

    evaluation = evaluate_clustering(
        X_scaled, labels, model, FINAL_MODEL_CONFIG
    )
    distribution = cluster_distribution(labels)
    profile = cluster_profile(df_valid, labels, FEATURES)

    clustered.to_csv(TABLES_DIR / "hasil_clustering_final_M6_B05.csv", index=False)
    evaluation.to_csv(EVALUATION_DIR / "evaluasi_model_final_M6_B05.csv", index=False)
    distribution.to_csv(EVALUATION_DIR / "distribusi_cluster_final_M6_B05.csv", index=False)
    profile.to_csv(TABLES_DIR / "profil_cluster_M6_B05.csv", index=False)

    joblib.dump(
        {"model": model, "scaler": scaler, "features": FEATURES,
         "config": FINAL_MODEL_CONFIG},
        EVALUATION_DIR / "model_final_M6_B05.joblib",
    )

    save_cluster_distribution(
        distribution, FIGURES_DIR / "distribusi_cluster_M6_B05.png"
    )

    print("Pipeline selesai.")
    print(evaluation.to_string(index=False))
    print(f"Hasil disimpan di: {EVALUATION_DIR}")


if __name__ == "__main__":
    main()
