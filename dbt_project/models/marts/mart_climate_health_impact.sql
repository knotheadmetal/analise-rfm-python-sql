SELECT
    c.date,
    c.country,
    c.daily_avg_temperature,
    c.daily_co2_emissions,
    h.respiratory_diseases,
    h.heat_mortality
FROM {{ ref("gold_daily_climate_summary") }} c
LEFT JOIN {{ source("public", "raw_health_data") }} h
ON c.date = h.date AND c.country = h.region


