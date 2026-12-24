import duckdb

duckdb.sql("""
    SELECT *
    FROM read_csv_auto('hotels.csv', sample_size=-1)
    LIMIT 5
""").show()

duckdb.sql("""
    SELECT COUNT(*) AS total_rows
    FROM read_csv_auto('hotels.csv', sample_size=-1)
""").show()
