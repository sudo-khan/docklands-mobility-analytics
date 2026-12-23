DROP TABLE IF EXISTS fact_docklands_mobility;

CREATE TABLE fact_docklands_mobility (
    recorded_at TIMESTAMP NOT NULL,
    transit_mode VARCHAR(60) NOT NULL,
    passenger_count INT NOT NULL CHECK (passenger_count >= 0),
    occupancy_rate_pct NUMERIC(5,2) NOT NULL CHECK (occupancy_rate_pct BETWEEN 0 AND 100),
    is_weekday SMALLINT NOT NULL CHECK (is_weekday IN (0, 1)),
    bottleneck_flag SMALLINT NOT NULL CHECK (bottleneck_flag IN (0, 1)),
    PRIMARY KEY (recorded_at, transit_mode)
);

CREATE INDEX idx_docklands_mode_time ON fact_docklands_mobility(transit_mode, recorded_at);
CREATE INDEX idx_docklands_bottleneck ON fact_docklands_mobility(bottleneck_flag);
