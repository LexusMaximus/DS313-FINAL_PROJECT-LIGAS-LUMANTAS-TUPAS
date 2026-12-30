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

duckdb.sql("""
    COPY (
        SELECT DATE_TRUNC('month', arrival_date)::DATE AS month,
            COUNT(*) AS total_bookings,
            ROUND(AVG(price_per_night), 2) AS average_price
        FROM 'silver.parquet'
        WHERE is_canceled = 0
        GROUP BY month
        ORDER BY month
    )
    TO 'gold_month.parquet'
    (FORMAT PARQUET);
""")

duckdb.sql("""
    COPY (
        SELECT country,
            COUNT(*) AS total
        FROM 'silver.parquet'
        GROUP BY country
        ORDER BY total DESC
        LIMIT 10
    )
    TO 'gold_country.parquet'
    (FORMAT PARQUET);
""")

duckdb.sql("SELECT * FROM 'gold_hotel.parquet'").show()
duckdb.sql("SELECT COUNT(*) AS gold_month_rows FROM 'gold_month.parquet'").show()
duckdb.sql("SELECT * FROM 'gold_country.parquet'").show()
