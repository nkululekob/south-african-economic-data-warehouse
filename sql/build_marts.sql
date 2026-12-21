DROP TABLE IF EXISTS fact_sa_annual_economy;

CREATE TABLE fact_sa_annual_economy (
    obs_year INT PRIMARY KEY,
    gdp_growth_pct NUMERIC(8,3),
    inflation_cpi_pct NUMERIC(8,3),
    unemployment_pct NUMERIC(8,3),
    govt_debt_pct_gdp NUMERIC(8,3),
    real_growth_vs_inflation_spread NUMERIC(8,3),
    updated_at TIMESTAMP
);

INSERT INTO fact_sa_annual_economy (
    obs_year,
    gdp_growth_pct,
    inflation_cpi_pct,
    unemployment_pct,
    govt_debt_pct_gdp,
    real_growth_vs_inflation_spread,
    updated_at
)
SELECT
    obs_year,
    MAX(CASE WHEN metric_name = 'gdp_growth_annual_pct' THEN obs_value END) AS gdp_growth_pct,
    MAX(CASE WHEN metric_name = 'inflation_cpi_annual_pct' THEN obs_value END) AS inflation_cpi_pct,
    MAX(CASE WHEN metric_name = 'unemployment_total_pct' THEN obs_value END) AS unemployment_pct,
    MAX(CASE WHEN metric_name = 'central_govt_debt_pct_gdp' THEN obs_value END) AS govt_debt_pct_gdp,
    ROUND(
        (MAX(CASE WHEN metric_name = 'gdp_growth_annual_pct' THEN obs_value END) -
         MAX(CASE WHEN metric_name = 'inflation_cpi_annual_pct' THEN obs_value END))::numeric,
        3
    ) AS real_growth_vs_inflation_spread,
    NOW() AS updated_at
FROM stg_worldbank_macro
GROUP BY obs_year;
