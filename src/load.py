import os
import logging
from pathlib import Path
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

def get_engine():
    user = os.getenv("POSTGRES_USER", "econ_admin")
    pwd = os.getenv("POSTGRES_PASSWORD", "econ_pass")
    host = os.getenv("POSTGRES_HOST", "127.0.0.1")
    port = os.getenv("POSTGRES_PORT", "5433")
    db = os.getenv("POSTGRES_DB", "sa_macro_dw")
    return create_engine(f"postgresql+psycopg2://{user}:{pwd}@{host}:{port}/{db}")


def load_dataframe(df: pd.DataFrame, table_name: str, engine) -> None:
    if df.empty:
        logging.warning("DataFrame for %s is empty. Nothing loaded.", table_name)
        return
    logging.info("Loading %d rows into %s", len(df), table_name)
    df.to_sql(table_name,engine,if_exists="replace",index=False)
    