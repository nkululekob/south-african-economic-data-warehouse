South African Economic Data Warehouse

An automated, containerized ELT pipeline built with Python, PostgreSQL, Docker, SQL, and GitHub Actions that ingests multi-frequency South African (ZAF) macroeconomic and provincial datasets, models them into an analytical fact table, and validates data integrity with pytest.

## 1. Architecture

```mermaid
flowchart LR
    A["World Bank V2 API"] --> D["Python Extract & Load"]
    B["SARB Web API"] --> D
    C["Stats SA Provincial CSV"] --> D
    D --> E[("PostgreSQL Staging")]
    E --> F["SQL Mart Transformations"]
    F --> G[("fact_sa_annual_economy")]
    G --> H["Pytest Data Quality Checks"]
```

## 2. Key Economic Findings & Warehouse Output (2021–2025)

![South Africa Macroeconomic Trends](assets/macro_trends.png)

* **Disinflation Trend:** Annual CPI inflation cooled steadily from `7.04%` in `2022` down to `3.21%` in `2025`, easing consumer price pressures.
* **Subdued GDP Expansion:** Real GDP growth moderated to `0.95%` in `2025` following the `4.53%` post-pandemic rebound in `2021`.
* **Persistent Labour Market Gap:** Unemployment remained elevated above `32%` across all five years (`32.39%` in `2025`), keeping the real growth-to-inflation spread negative.

obs_year	gdp_growth_pct	inflation_cpi_pct	unemployment_pct	real_growth_vs_inflation_spread

  2025          0.946           	3.206	           32.391	              -2.259

  2024          0.459	            4.361	           32.279	               -3.902

  2023          0.604	            6.075	           32.098	               -5.471

  2022          2.195	            7.040	           33.268	               -4.845

  2021          4.533	            4.619	           34.007	               -0.086



## 3. Tech Stack & Engineering Highlights
   
• Language & Ingestion: Python (requests, pandas, pathlib, logging, python-dotenv)

• Warehouse & Containerization: PostgreSQL 16 via Docker Compose

• SQL Modeling: Idempotent analytical mart creation (sql/build_marts.sql) using conditional aggregation (CASE WHEN) to pivot vertical API series into a wide annual fact table

• Fault-Tolerant Extraction: Graceful fallback logging when external government endpoints time out or experience transient downtime

• Automated CI/CD & Quality Gates: GitHub Actions spins up an isolated PostgreSQL service container on every push and daily at 06:00 SAST (04:00 UTC), executing the full ELT pipeline followed by pytest checks for table row counts, year uniqueness, and valid percentage bounds (0–100)



