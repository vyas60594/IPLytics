# IPLytics: End-to-End IPL Data Analysis 🏏

Welcome to **IPLytics**, a comprehensive Data Engineering and Analytics project. This project automates the journey of raw cricket data from a messy CSV to a professional, interactive dashboard.

---

## 📖 Project Documentation
I have created detailed guides for every aspect of this project to help you understand and present it confidently:

- 📂 **[Directory Structure & File Roles](docs/Structure.md)**: What every folder and file does.
- ⚙️ **[ETL Pipeline Logic](docs/ETL_Logic.md)**: How data is extracted, cleaned, and loaded.
- 📊 **[Analytics & SQL Depth](docs/Analytics_Logic.md)**: Explanation of the complex queries used for insights.
- 🎙️ **[Interview & Presentation Guide](docs/Interview_Guide.md)**: EXACTLY what to say in an interview!

---

## 🚀 Quick Start

### 1. Setup Environment
```bash
pip install -r requirements.txt
```

### 2. Run the ETL Pipeline
This script processes the raw CSV data into a clean SQLite database.
```bash
python scripts/etl_process.py
```

### 3. Launch the Dashboard
Open the interactive Streamlit interface.
```bash
streamlit run app/dashboard.py
```

---

## 🏗️ Architecture at a Glance
- **Extract**: Loads historical IPL match data from `data/raw/`.
- **Transform**: Uses **Pandas** to standardize team names, handle null values, and format dates.
- **Load**: Persists cleaned data into a **Relational SQLite Database**.
- **Analyze**: Executes advanced **SQL** queries via **SQLAlchemy**.
- **Visualize**: Displays interactive charts and metrics using **Streamlit** and **Plotly**.

## 🛠️ Tech Stack
| Tier | Technology |
| :--- | :--- |
| **Language** | Python 3.x |
| **Data Cleaning** | Pandas, NumPy |
| **Database** | SQLite, SQLAlchemy |
| **Visualization** | Plotly Express |
| **Web Framework** | Streamlit |

---
*Created for portfolio and interview preparation.*

