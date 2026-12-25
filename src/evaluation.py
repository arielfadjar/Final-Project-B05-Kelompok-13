import pandas as pd
from sklearn.metrics import (
    silhouette_score,
    davies_bouldin_score,
    calinski_harabasz_score,
)


def evaluate_clustering(X_scaled, labels, model, config):
    """Menghitung metrik evaluasi clustering tanpa menyebutnya akurasi."""
    return pd.DataFrame([{
        "Model": "K-Means Final M6",
        "Jumlah_Observasi": int(X_scaled.shape[0]),
        "Jumlah_Fitur": int(X_scaled.shape[1]),
        "Jumlah_Cluster": int(config["n_clusters"]),
        "Init": config["init"],
        "N_Init": int(config["n_init"]),
        "Max_Iter": int(config["max_iter"]),
        "Random_State": int(config["random_state"]),
        "Silhouette_Score": silhouette_score(X_scaled, labels),
        "Davies_Bouldin_Index": davies_bouldin_score(X_scaled, labels),
        "Calinski_Harabasz_Score": calinski_harabasz_score(X_scaled, labels),
        "Inertia": model.inertia_,
    }])


def cluster_distribution(labels):
    counts = pd.Series(labels, name="Cluster").value_counts().sort_index()
    result = counts.rename("Jumlah_Data").reset_index()
    result["Persentase"] = result["Jumlah_Data"] / result["Jumlah_Data"].sum() * 100
    return result


def cluster_profile(df_valid, labels, features):
    data = df_valid[features].copy()
    data["Cluster"] = labels
    return data.groupby("Cluster")[features].mean().reset_index()
