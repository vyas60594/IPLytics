# IPLytics: Project Structure & File Roles

This document explains the organization of the **IPLytics** project and the responsibility of each file.

## 📁 Directory Tree

```text
IPLytics/
├── app/                  # Frontend Layer
│   └── dashboard.py      # Streamlit UI & Visualizations
├── data/                 # Persistence Layer
│   ├── raw/              # Immutable Source Data (CSV)
│   └── iplytics.db       # Relational Database (SQLite)
├── docs/                 # Documentation (Project Guide)
├── scripts/              # Backbone / Logic Layer
│   ├── etl_process.py    # Data Pipeline (Cleaner/Loader)
│   ├── analytics.py      # Data Engineering (SQL Queries)
│   └── config.py         # Environmental Configuration
├── requirements.txt      # Dependency Management
└── README.md             # Quick Start Guide
```

---

## 📄 File-by-File Analysis

### 1. `app/dashboard.py` (The Interactive UI)
- **Role**: This is the "face" of the project. Built using **Streamlit**, it allows non-technical users to explore IPL trends.
- **Key Features**:
  - Sidebar filters for Season.
  - High-level metrics (Total Matches, Cities, etc.).
  - Tabs for Team Stats, Player Highlights, and Raw Data viewing.
  - Interactive charts powered by **Plotly**.

### 2. `scripts/etl_process.py` (The Data Engine)
- **Role**: Implements the **ETL (Extract, Transform, Load)** pipeline. It ensures the data is "clean" before it hits the database.
- **Workflow**:
  - **Extract**: Reads `matches.csv`.
  - **Transform**: Corrects team names (e.g., Delhi Daredevils ⮕ Delhi Capitals), handles missing city names, and formats dates.
  - **Load**: Uses `pandas.to_sql` to save data into `iplytics.db`.

### 3. `scripts/analytics.py` (The Logic Hub)
- **Role**: Houses the complex data logic. It separates "getting the data" from "displaying the data."
- **Design Pattern**: 
  - Uses **SQLAlchemy** for database connection.
  - Contains modular functions (e.g., `team_win_percentage()`) that return clean Pandas DataFrames.
  - Demonstrates proficiency in **Advanced SQL** (Joins, CTEs, Unions).

### 4. `scripts/config.py` (The Control Center)
- **Role**: Stores global variables like database paths.
- **Benefit**: If we switch from SQLite to PostgreSQL, we only change the connection string here, and the rest of the project continues to work.

### 5. `data/iplytics.db` (The Database)
- **Role**: A lightweight, serverless relational database.
- **Benefit**: Keeps data organized in tables, allowing for much faster and more complex querying than simple CSV files.

### 6. `requirements.txt` (The Blueprint)
- **Role**: Lists all libraries (Pandas, Streamlit, etc.) needed to run the project.
- **Command**: `pip install -r requirements.txt`
