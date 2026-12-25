from pathlib import Path

# Root folder proyek: satu tingkat di atas folder src.
ROOT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = ROOT_DIR / "data" / "cleaned_global_water_consumption.csv"
RESULTS_DIR = ROOT_DIR / "results"
TABLES_DIR = RESULTS_DIR / "tables"
EVALUATION_DIR = RESULTS_DIR / "evaluation"
FIGURES_DIR = RESULTS_DIR / "figures"

FEATURES = [
    "Total Water Consumption (Billion Cubic Meters)",
    "Per Capita Water Use (Liters per Day)",
    "Agricultural Water Use (%)",
    "Industrial Water Use (%)",
    "Household Water Use (%)",
    "Rainfall Impact (Annual Precipitation in mm)",
    "Groundwater Depletion Rate (%)",
]

FINAL_MODEL_CONFIG = {
    "n_clusters": 9,
    "init": "random",
    "n_init": 50,
    "max_iter": 300,
    "random_state": 42,
}
