import duckdb

duckdb.sql("""
    COPY (
        SELECT
            hotel,
            is_canceled,
            STRPTIME(CONCAT(arrival_date_year, ' ', arrival_date_month, ' ', arrival_date_day_of_month), '%Y %B %d')::DATE AS arrival_date,
            stays_in_weekend_nights + stays_in_week_nights AS total_nights,
            adults,
            COALESCE(TRY_CAST(children AS INTEGER), 0) AS children,
            babies,
            REPLACE(TRIM(meal), 'Undefined', 'SC') AS meal,
            REPLACE(country, 'NULL', 'Unknown') AS country,
            market_segment,
            adr AS price_per_night
        FROM 'bronze.parquet'
        WHERE adr >= 0
            AND adr < 5000
            AND adults + COALESCE(TRY_CAST(children AS INTEGER), 0) + babies > 0
    )
    TO 'silver.parquet'
    (FORMAT PARQUET);
""")

duckdb.sql("SELECT * FROM 'silver.parquet'").show()
