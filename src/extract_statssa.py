import logging
from pathlib import Path
import pandas as pd

def load_statssa_provincial(file_path: str ="data/raw/provincial_indicators.csv") -> pd.DataFrame:
    path = Path(file_path)
    if not path.exists():
        logging.warning("Stats SA file not found at %s. Skipping flat-file ingestion.",path)
        return pd.DataFrame()

    logging.info("Reading Stats SA provincial file from %s",path)
    df = pd.read_csv(path)
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    df["ingested_at"] = pd.Timestamp.utcnow()
    return df