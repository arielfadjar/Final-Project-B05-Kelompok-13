from sklearn.cluster import KMeans


def build_final_model(config):
    """Membuat K-Means menggunakan konfigurasi final M6 Project B05."""
    return KMeans(
        n_clusters=int(config["n_clusters"]),
        init=config["init"],
        n_init=int(config["n_init"]),
        max_iter=int(config["max_iter"]),
        random_state=int(config["random_state"]),
    )


def fit_final_model(X_scaled, config):
    model = build_final_model(config)
    labels = model.fit_predict(X_scaled)
    return model, labels
