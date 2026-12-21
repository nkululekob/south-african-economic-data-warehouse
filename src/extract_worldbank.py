import logging
import requests
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

INDICATORS = {
    "NY.GDP.MKTP.KD.ZG": "gdp_growth_annual_pct",
    "FP.CPI.TOTL.ZG": "inflation_cpi_annual_pct",
    "SL.UEM.TOTL.ZS": "unemployment_total_pct",
    "GC.DOD.TOTL.GD.ZS": "central_govt_debt_pct_gdp",
}

def fetch_sa_macro_indicators() -> pd.DataFrame:
    records = []
    base_url = "https://" + "api.worldbank.org"
    query = "?format=json&per_page=100"

    for code, metric_name in INDICATORS.items():
        endpoint = f"/v2/country/ZAF/indicator/{code}"
        url = base_url + endpoint + query
        logging.info("Fetching %s (%s)", metric_name, code)
        res = requests.get(url, timeout=15)
        res.raise_for_status()
        payload = res.json()

        for row in payload[1]:
            if row["value"] is not None:
                records.append({
                    "country_iso3": row["countryiso3code"],
                    "indicator_code": code,
                    "metric_name": metric_name,
                    "obs_year": int(row["date"]),
                    "obs_value": float(row["value"]),
                    "ingested_at": pd.Timestamp.utcnow(),
                })

    return pd.DataFrame(records)
