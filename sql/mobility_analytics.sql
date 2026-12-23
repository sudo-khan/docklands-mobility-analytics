-- ============================================================================
-- MODEL 1: Weekday Peak vs. Off-Peak Bottleneck Share by Transit Mode
-- ============================================================================
WITH mode_summary AS (
    SELECT
        transit_mode,
        COUNT(*) AS total_intervals,
        SUM(passenger_count) AS total_passengers,
        ROUND(AVG(occupancy_rate_pct), 2) AS avg_occupancy_pct,
        SUM(bottleneck_flag) AS bottleneck_intervals
    FROM fact_docklands_mobility
    WHERE is_weekday = 1
    GROUP BY transit_mode
)
SELECT
    transit_mode,
    total_passengers,
    ROUND((total_passengers::NUMERIC / SUM(total_passengers) OVER ()) * 100, 2) AS mode_share_pct,
    avg_occupancy_pct,
    ROUND((bottleneck_intervals::NUMERIC / total_intervals) * 100, 2) AS bottleneck_rate_pct
FROM mode_summary
ORDER BY total_passengers DESC;

-- ============================================================================
-- MODEL 2: Rolling 1-Hour (4-Interval) Peak Congestion Windows per Mode
-- ============================================================================
WITH hourly_congestion AS (
    SELECT
        transit_mode,
        EXTRACT(HOUR FROM recorded_at)::INT AS commute_hour,
        ROUND(AVG(passenger_count), 1) AS avg_passengers_15m,
        ROUND(AVG(occupancy_rate_pct), 2) AS avg_occupancy_pct
    FROM fact_docklands_mobility
    WHERE is_weekday = 1
    GROUP BY transit_mode, EXTRACT(HOUR FROM recorded_at)
)
SELECT
    transit_mode,
    commute_hour,
    avg_passengers_15m,
    avg_occupancy_pct,
    DENSE_RANK() OVER (PARTITION BY transit_mode ORDER BY avg_occupancy_pct DESC) AS congestion_rank
FROM hourly_congestion
ORDER BY transit_mode, congestion_rank;
