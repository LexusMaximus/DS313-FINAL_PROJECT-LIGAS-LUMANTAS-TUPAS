import duckdb

duckdb.sql("""
    COPY (
        SELECT hotel,
            COUNT(*) AS total_bookings,
            ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate
        FROM 'silver.parquet'
        GROUP BY hotel
    )
    TO 'gold_hotel.parquet'
    (FORMAT PARQUET);
""")
