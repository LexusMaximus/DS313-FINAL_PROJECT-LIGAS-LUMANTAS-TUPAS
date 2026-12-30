# Hotel Bookings ETL & Dashboard

ADBMS final project using DuckDB, Parquet, and Streamlit on `hotels.csv` (no pandas).

## Group Members
- Lumantas - Bronze layer
- Tupas - Silver and Gold layers
- Ligas - Dashboard

## Files
- `hotels.csv`
- `extract.py` -> `bronze.parquet`
- `transform.py` -> `silver.parquet`
- `gold.py` -> `gold_hotel.parquet`, `gold_month.parquet`, `gold_country.parquet`
- `app.py`

## How to Run
Run these in order:
```
python extract.py
python transform.py
python gold.py
streamlit run app.py
```
