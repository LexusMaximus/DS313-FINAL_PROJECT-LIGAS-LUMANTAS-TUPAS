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

st.subheader("Summary per Hotel")
st.caption("Total bookings and cancellation rate across all cleaned bookings.")
st.dataframe(by_hotel)

st.subheader("Cancel Rate per Hotel (%)")
st.bar_chart(by_hotel, x="hotel", y="cancel_rate")

st.subheader("Bookings per Month")
st.caption("Non-canceled bookings only (is_canceled = 0).")
st.line_chart(by_month, x="month", y="total_bookings")

st.subheader("Average Price per Night per Month")
st.caption("Average ADR for non-canceled bookings.")
st.line_chart(by_month, x="month", y="average_price")

st.subheader("Top 10 Countries")
st.caption("All bookings, ranked by country total (top 10 only).")
st.bar_chart(by_country, x="country", y="total")
