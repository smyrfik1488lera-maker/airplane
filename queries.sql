CREATE TABLE IF NOT EXISTS countries (
    country_id SERIAL PRIMARY KEY,
    country_name VARCHAR(100) UNIQUE NOT NULL,
    lamin FLOAT NOT NULL,
    lamax FLOAT NOT NULL,
    lomin FLOAT NOT NULL,
    lomax FLOAT NOT NULL
);

CREATE TABLE IF NOT EXISTS aeroplanes (
    aeroplane_id SERIAL PRIMARY KEY,
    icao24 VARCHAR(20) NOT NULL,
    callsign VARCHAR(20),
    origin_country VARCHAR(100),
    velocity FLOAT,
    baro_altitude FLOAT,
    country_id INT REFERENCES countries(country_id) ON DELETE CASCADE