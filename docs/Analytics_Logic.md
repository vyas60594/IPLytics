# IPLytics: Analytics & SQL Depth

The `scripts/analytics.py` file is where we demonstrate our ability to handle complex data queries using **SQL**.

## 🧠 Key Analytical Concepts

### 1. Win Percentage Calculation
Calculating win percentage is tricky because a team plays in two columns: `team1` and `team2`.
- **The Solution**: We use a `UNION ALL` query in SQL to combine `team1` and `team2` counts to get total matches played, then join that with the `winner` count.
- **SQL Skill**: Demonstrates understanding of **Set Operations** and **Joins**.

### 2. Toss Impact Analysis
Does winning the toss help you win the match?
- **Logic**: We use a `CASE WHEN` statement in SQL: `SUM(CASE WHEN toss_winner = winner THEN 1 ELSE 0 END)`.
- **Result**: This allows us to calculate a specific "Toss-to-Match Win Ratio."

### 3. Season-wise Champions
The dataset doesn't have a "Champion" column. We have to derive it.
- **Logic**: The champion of a season is the winner of the *last* match played in that season.
- **SQL Skill**: We use a **Subquery** with `MAX(date)` grouped by `season`.

---

## 🛠️ Technology Stack
- **SQLAlchemy (Core)**: We use SQLAlchemy to send raw SQL queries to the database. This is better than using an ORM (Object Relational Mapper) for complex analytics because it gives us full control over performance and precision.
- **Pandas**: Once the SQL query is done, the result is returned as a Pandas DataFrame, making it easy to plot in the dashboard.

---

## 💡 Interview Tip
If asked about your SQL skills, say:
> *"In this project, I used raw SQL queries within Python to perform complex aggregations. I wrote queries using UNIONS and Subqueries to calculate metrics like team win percentages across both home and away matches, which would have been much harder to do with simple filtering."*
