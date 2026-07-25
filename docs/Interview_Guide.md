# IPLytics: The Interview/Presentation Master Script

Use this guide to explain your project confidently in 2 minutes or less.

## 🎙️ The 30-Second Elevator Pitch
"IPLytics is an end-to-end data engineering project that automates the analysis of IPL cricket data. I built a custom ETL pipeline to clean and standardize historical match records, stored them in a relational SQLite database, and developed an interactive Streamlit dashboard for real-time visualization of team and player performance."

---

## 📋 The "Confident Speaker" Checklist

### 1. Start with the "Why" (The Problem)
*"I chose this project because IPL data is historically inconsistent. Team names change, cities are missing, and calculating win percentages requires combining data from multiple columns. I wanted to build a system that handles these messy real-world data issues automatically."*

### 2. Explain the "How" (The Architecture)
*"The project follows a 3-tier architecture:*
1.  * **Data Layer**: Raw CSV files stored locally.
2.  * **Logic Layer**: A Python-based ETL engine that standardizes team names and a SQL-backed analytics module for complex metrics.
3.  * **Presentation Layer**: A Streamlit web app that provides interactive filters and visualizations using Plotly charts."*

### 3. Highlight a "Hard Problem" (The Growth)
*"One challenge was calculating the 'Season Champion.' Since the data doesn't explicitly label the final match, I had to write a SQL subquery that identifies the winner of the latest match in each season. This taught me how to derive insights from data that isn't immediately obvious."*

---

## ❓ Common Questions & Your Answers

**Q: Why use SQLite instead of just reading CSVs in the dashboard?**
**A:** *"Reading CSVs directly in the dashboard is inefficient as the data grows. By using SQLite, I can use indexed SQL queries to filter data at the database level, which is much faster and more scalable. It also keeps the data organized in a relational format."*

**Q: How did you handle teams like 'Delhi Daredevils' becoming 'Delhi Capitals'?**
**A:** *"I implemented a normalization dictionary in the ETL phase. This ensures that when a user looks at the history of the Delhi Capitals, the results from their previous name are included, giving a comprehensive and accurate view of the team's history."*

**Q: Can this project be scaled?**
**A:** *"Yes. Because I used SQLAlchemy for the database connection and a modular script structure, we could easily swap the local SQLite file for a cloud database like PostgreSQL or AWS RDS with just one line of configuration change."*
