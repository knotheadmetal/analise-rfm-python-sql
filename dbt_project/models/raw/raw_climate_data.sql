SELECT
    timestamp,
    country,
    avg_temperature,
    co2_emissions,
    precipitation,
    extreme_events
FROM {{ source("public", "raw_climate_data") }}


