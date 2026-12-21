import logging
from pathlib import Path
from sqlalchemy import text
from extract_worldbank import fetch_sa_macro_indicators
from extract_sarb import fetch_sarb_rates
from extract_statssa import load_statssa_provincial
from load import get_engine, load_dataframe

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

def run_sql_script(sql_path: str, engine) -> None:
    query = Path(sql_path).read_text(encoding="utf-8")
    logging.info("Executing SQL transformation: %s",sql_path)
    with engine.begin() as conn:
        conn.execute(text(query))

def main() -> None:
    logging.info("Starting South African Economic ELT Pipeline")
    engine = get_engine()

    # 1. Extract
    df_wb = fetch_sa_macro_indicators()
    df_sarb = fetch_sarb_rates()
    df_statssa = load_statssa_provincial()

    # 2. Load Staging
    load_dataframe(df_wb, "stg_worldbank_macro", engine)
    load_dataframe(df_sarb, "stg_sarb_rates", engine)
    load_dataframe (df_statssa, "stg_statssa_provincial", engine)

    # 3. Transform Analytics Marts
    run_sql_script("sql/build_marts.sql", engine)
    logging.info("Pipeline finished successfully.")

if __name__ == "__main__":
    main()