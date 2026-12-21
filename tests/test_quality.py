import pandas as pd
from src.load import get_engine

def test_fact_table_not_empty():
    engine = get_engine()
    df = pd.read_sql("SELECT * FROM fact_sa_annual_economy", engine)
    assert len(df) > 10, "Expected at least 10 years of macroeconomic history"


def test_no_duplicate_years():
    engine = get_engine()
    df = pd.read_sql("SELECT obs_year FROM fact_sa_annual_economy", engine)
    assert df["obs_year"].is_unique,"Duplicate observation years detected"

def test_unemployment_bounds():
    engine = get_engine()
    df = pd.read_sql(
        "SELECT unemployment_pct FROM fact_sa_annual_economy WHERE unemployment_pct IS NOT NULL",
        engine,
    )
    assert ((df["unemployment_pct"] >= 0) & (df["unemployment_pct"] <= 100)).all(), (
        "Unemployment percentage out of valid 0-100 range"
    )
