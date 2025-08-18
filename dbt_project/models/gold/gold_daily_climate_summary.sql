SELECT
    date,
    country,
    AVG(avg_temperature) as daily_avg_temperature,
    SUM(co2_emissions) as daily_co2_emissions,
    SUM(precipitation) as daily_precipitation
FROM {{ ref("silver_climate_data") }}
GROUP BY date, country


