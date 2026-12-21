import logging
import requests
import pandas as pd

def fetch_sarb_rates() -> pd.DataFrame:
    base_url = "https://" + "custom.resbank.co.za"
    endpoint = "/SarbWebApi/WebIndicators/CurrentMarketRates"
    url = base_url + endpoint
    logging.info("Fetching current market rates from SARB API")
    try:
        res = requests.get(url, headers={"Accept": "application/json"}, timeout=15)
        res.raise_for_status()
        df = pd.DataFrame(res.json())
        df["ingested_at"] = pd.Timestamp.utcnow()
        return df
    except requests.RequestException as exc:
        logging.warning("SARB API unavailable (%s). Skipping SARB ingestion.", exc)
        return pd.DataFrame()
