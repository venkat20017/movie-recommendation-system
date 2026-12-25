from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"

DATA_RAW = DATA_DIR / "raw_data"

DATA_PROCESSED = DATA_DIR / "processed_data"

MODEL_DIR = PROJECT_ROOT / "models"

MODEL_FILE = MODEL_DIR / "svd_recommender.joblib"