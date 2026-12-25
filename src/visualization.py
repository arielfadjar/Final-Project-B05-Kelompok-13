from pathlib import Path
import matplotlib.pyplot as plt


def save_cluster_distribution(distribution, output_path):
    """Menyimpan grafik distribusi observasi pada setiap cluster."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(10, 6))
    plt.bar(
        distribution["Cluster"].astype(str),
        distribution["Jumlah_Data"],
    )
    plt.title("Distribusi Jumlah Observasi Setiap Cluster")
    plt.xlabel("Cluster")
    plt.ylabel("Jumlah Observasi")
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()
