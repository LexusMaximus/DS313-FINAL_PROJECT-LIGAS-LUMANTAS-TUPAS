# Hotel Bookings ETL & Dashboard

This is our ADBMS final project. It reads the `hotels.csv` dataset and processes it using DuckDB and Parquet following the Bronze, Silver, and Gold layers, then shows the results in a simple Streamlit dashboard. We didn't use pandas anywhere, everything runs on raw DuckDB SQL.

## Group Members

* **Lumantas** — Bronze layer (`hotels.csv`, `extract.py`, `bronze.parquet`)
* **Tupas** — Silver and Gold layers (`transform.py`, `silver.parquet`, `gold.py`, `gold_*.parquet`)
* **Ligas** — Dashboard (`app.py`)

## Files in This Repo

* `hotels.csv` — Raw dataset (119,390 rows, 32 columns).
* `extract.py` — Reads `hotels.csv` and saves it as `bronze.parquet` without cleaning anything yet.
* `bronze.parquet` — Raw extracted data in Parquet format.
* `transform.py` — Cleans `bronze.parquet` (removes exact duplicate rows, parses the arrival date, calculates total nights, fixes missing/null `children`, `meal`, and `country` values, and filters out invalid prices or bookings with 0 guests) and saves it to `silver.parquet`.
* `silver.parquet` — Cleaned dataset.
* `gold.py` — Groups `silver.parquet` into 3 smaller summary tables.
* `gold_hotel.parquet` — Total bookings and cancel rate (%) per hotel.
* `gold_month.parquet` — Monthly non-canceled bookings and average price per night.
* `gold_country.parquet` — Top 10 countries by total bookings.
* `app.py` — Streamlit dashboard that reads only the Gold Parquet files.

## How to Run

Make sure you have `duckdb` and `streamlit` installed, then run the scripts in order:

```
python extract.py
python transform.py
python gold.py
streamlit run app.py
```

The last command will open the dashboard in your browser showing the summary metrics, hotel table, cancel rate chart, monthly trends, and top 10 countries.
