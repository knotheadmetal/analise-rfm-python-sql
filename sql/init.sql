CREATE TABLE IF NOT EXISTS raw_climate_data (
    timestamp TIMESTAMP,
    country VARCHAR(255),
    avg_temperature FLOAT,
    co2_emissions FLOAT,
    precipitation FLOAT,
    extreme_events VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS raw_health_data (
    date DATE,
    region VARCHAR(255),
    temperature FLOAT,
    respiratory_diseases FLOAT,
    heat_mortality FLOAT,
    air_quality FLOAT
);

CREATE TABLE IF NOT EXISTS raw_earth_surface_temperature (
    date DATE,
    latitude FLOAT,
    longitude FLOAT,
    temperature FLOAT,
    uncertainty FLOAT
);


