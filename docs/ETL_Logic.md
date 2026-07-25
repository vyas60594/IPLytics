# IPLytics: ETL Pipeline Logic

The **ETL (Extract, Transform, Load)** process is the most critical part of a Data Engineering project. Here is how it works in IPLytics.

## 1. Extract (Getting the Data)
- We use the `pandas` library to read the raw `matches.csv` file.
- The raw data is messy: it has missing values for matches that had no result and outdated team names.

## 2. Transform (Cleaning & Standardizing)
This is where the "heavy lifting" happens in `scripts/etl_process.py`:
- **Missing Value Imputation**: 
  - `city` is filled with "Unknown" if missing.
  - `winner` is filled with "No Result" for abandoned matches.
- **Data Normalization**: 
  - IPL team names change frequently (e.g., Kings XI Punjab ⮕ Punjab Kings). 
  - We use a Python dictionary to map old names to modern ones to ensure analysis is consistent across all seasons.
- **Type Casting**: 
  - The `date` column is converted to a proper `datetime` object to allow for time-series analysis.

## 3. Load (Saving for the Future)
- Instead of using CSV files for the dashboard (which are slow), we load the data into a **SQLite Database**.
- We use `df.to_sql()` with `if_exists="replace"`, ensuring that every time we run the ETL, the database is updated with fresh, clean results.

---

## 💡 Why this matters for an Interview
If asked about data quality, you can say:
> *"I built a custom ETL pipeline to handle data inconsistencies. For example, I implemented a name-standardization logic to merge records of teams that changed their names over seasons, ensuring our win-percentage calculations are historically accurate."*
