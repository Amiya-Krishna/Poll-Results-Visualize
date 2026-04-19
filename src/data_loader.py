import pandas as pd
from src.config import DATA_PATH
from src.logger import logger
import os

def load_data():
    try:
        logger.info("Loading dataset...")

        if not os.path.exists(DATA_PATH):
            raise FileNotFoundError(f"File not found: {DATA_PATH}")

        df = pd.read_csv(DATA_PATH)
        df.columns = df.columns.str.strip()

        if df.empty:
            raise ValueError("Dataset is empty")

        logger.info(f"Data loaded successfully: {len(df)} rows")
        return df

    except Exception as e:
        logger.error(f"Data loading failed: {e}")
        return None