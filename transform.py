import duckdb

duckdb.sql("""
    COPY (
        WITH deduped AS (
            SELECT DISTINCT *
            FROM 'bronze.parquet'
        )
        SELECT
            hotel,
            is_canceled,
            STRPTIME(CONCAT(arrival_date_year, ' ', arrival_date_month, ' ', arrival_date_day_of_month), '%Y %B %d')::DATE AS arrival_date,
            stays_in_weekend_nights + stays_in_week_nights AS total_nights,
            adults,
            COALESCE(TRY_CAST(children AS INTEGER), 0) AS children,
            babies,
            REPLACE(TRIM(meal), 'Undefined', 'SC') AS meal,
            CASE
                WHEN country IS NULL OR TRIM(country) IN ('', 'NULL') THEN 'Unknown'
                ELSE TRIM(country)
            END AS country,
            market_segment,
            adr AS price_per_night
        FROM deduped
        -- Keep baseline filters (adr in [0, 5000) and at least 1 guest); total_nights = 0 rows are kept as in baseline
        WHERE adr >= 0
            AND adr < 5000
            AND adults + COALESCE(TRY_CAST(children AS INTEGER), 0) + babies > 0
    )
    TO 'silver.parquet'
    (FORMAT PARQUET);
""")

duckdb.sql("SELECT COUNT(*) AS bronze_rows FROM 'bronze.parquet'").show()
duckdb.sql("SELECT COUNT(*) AS silver_rows FROM 'silver.parquet'").show()
duckdb.sql("SELECT * FROM 'silver.parquet' LIMIT 5").show()
