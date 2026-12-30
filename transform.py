import duckdb

duckdb.sql("""
    SELECT
        hotel,
        is_canceled,
        arrival_date_year,
        arrival_date_month,
        arrival_date_day_of_month,
        stays_in_weekend_nights,
        stays_in_week_nights,
        adults,
        children,
        babies,
        meal,
        country,
        market_segment,
        adr
    FROM 'bronze.parquet'
    LIMIT 10
""").show()
