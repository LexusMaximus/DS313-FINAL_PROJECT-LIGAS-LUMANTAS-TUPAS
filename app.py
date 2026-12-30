import duckdb
import streamlit as st

st.title("Hotel Bookings Dashboard")

by_hotel = duckdb.sql("""
    SELECT *
    FROM 'gold_hotel.parquet'
""")

by_month = duckdb.sql("""
    SELECT *
    FROM 'gold_month.parquet'
""")

by_country = duckdb.sql("""
    SELECT *
    FROM 'gold_country.parquet'
""")

st.write("Summary per Hotel")
st.dataframe(by_hotel)
