import duckdb

duckdb.sql("""
    COPY (
        SELECT *
        FROM read_csv_auto('hotels.csv', sample_size=-1)
    )
    TO 'bronze.parquet'
    (FORMAT PARQUET);
""")
