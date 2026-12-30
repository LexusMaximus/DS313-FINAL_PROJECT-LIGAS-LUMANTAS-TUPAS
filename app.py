import duckdb
import streamlit as st

st.title("Hotel Bookings Dashboard")

total_bookings, overall_cancel_rate = duckdb.sql("""
    SELECT
        SUM(total_bookings) AS total_bookings,
        ROUND(SUM(total_bookings * cancel_rate) / SUM(total_bookings), 2) AS overall_cancel_rate
    FROM 'gold_hotel.parquet'
""").fetchone()

peak_month_bookings = duckdb.sql("""
    SELECT MAX(total_bookings)
    FROM 'gold_month.parquet'
""").fetchone()[0]

col1, col2, col3 = st.columns(3)
col1.metric("Total Bookings", f"{total_bookings:,}")
col2.metric("Overall Cancel Rate", f"{overall_cancel_rate}%")
col3.metric("Peak Monthly Bookings", f"{peak_month_bookings:,}")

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
