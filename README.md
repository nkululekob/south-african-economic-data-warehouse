# South African Macroeconomic & Public Finance Data Warehouse

An automated, containerized ELT pipeline built with **Python, PostgreSQL, Docker, SQL, and GitHub Actions**. It ingests multi-frequency macroeconomic and provincial indicators for South Africa (`ZAF`), harmonizes them into an analytical fact table, and validates data integrity with `pytest`.

## Architecture

```mermaid
flowchart LR
    A[World Bank V2 API] --> D[Python Extract & Load]
    B[SARB Web API] --> D
    C[Stats SA Provincial CSV] --> D
    D --> E[(PostgreSQL Staging)]
    E --> F[SQL Mart Transformations]
    F --> G[(fact_sa_annual_economy)]
    G --> H[Pytest Data Quality Checks]
