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

st.write("Cancel Rate per Hotel (%)")
st.bar_chart(by_hotel, x="hotel", y="cancel_rate")

st.write("Bookings per Month (not canceled)")
st.line_chart(by_month, x="month", y="total_bookings")

st.write("Average Price per Night per Month")
st.line_chart(by_month, x="month", y="average_price")
