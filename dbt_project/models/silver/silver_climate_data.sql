SELECT
    CAST(timestamp AS DATE) as date,
    country,
    avg_temperature,
    co2_emissions,
    precipitation,
    extreme_events
FROM {{ ref("raw_climate_data") }}
WHERE avg_temperature IS NOT NULL


