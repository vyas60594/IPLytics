"""
analytics.py
------------
All IPL analytics SQL queries against the local SQLite database.
Returns clean DataFrames consumed by the Streamlit dashboard.

This module demonstrates the data engineering pattern:
  - Raw SQL queries (no ORM)
  - Reusable, typed functions
  - Clean separation of data logic from UI logic
  - Parameterized queries to prevent SQL injection

Run the ETL first:  python scripts/etl_process.py
Then test queries:  python scripts/analytics.py
"""

import os
import sys
import pandas as pd
from sqlalchemy import create_engine, text

# Import DB config
sys.path.insert(0, os.path.dirname(__file__))
from config import DB_URL


def get_engine():
    """Return a fresh SQLAlchemy engine connected to PostgreSQL."""
    return create_engine(DB_URL)


# ─── 1. Load All Matches ─────────────────────────────────────────────────────

def load_all_matches() -> pd.DataFrame:
    """Load the full matches table from PostgreSQL."""
    engine = get_engine()
    with engine.connect() as conn:
        df = pd.read_sql_query(text("SELECT * FROM matches"), conn)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    return df


# ─── 2. Most Successful Teams (Total Wins) ───────────────────────────────────

def most_successful_teams() -> pd.DataFrame:
    """Returns total wins per team, sorted descending."""
    query = text("""
        SELECT winner AS team, COUNT(*) AS total_wins
        FROM matches
        WHERE winner IS NOT NULL
          AND winner NOT IN ('', 'No Result')
        GROUP BY winner
        ORDER BY total_wins DESC
    """)
    engine = get_engine()
    with engine.connect() as conn:
        return pd.read_sql_query(query, conn)


# ─── 3. Team Win Percentage ──────────────────────────────────────────────────

def team_win_percentage() -> pd.DataFrame:
    """
    Calculates total_matches, total_wins, win_percentage per team.
    Uses UNION ALL to count appearances as both team1 and team2.
    """
    query = text("""
        SELECT
            t.team,
            t.total_matches,
            COALESCE(w.total_wins, 0) AS total_wins,
            ROUND(COALESCE(w.total_wins, 0) * 100.0 / t.total_matches, 1) AS win_percentage
        FROM (
            SELECT team, SUM(played) AS total_matches
            FROM (
                SELECT team1 AS team, COUNT(*) AS played FROM matches GROUP BY team1
                UNION ALL
                SELECT team2 AS team, COUNT(*) AS played FROM matches GROUP BY team2
            ) sub
            GROUP BY team
        ) t
        LEFT JOIN (
            SELECT winner AS team, COUNT(*) AS total_wins
            FROM matches
            WHERE winner IS NOT NULL AND winner NOT IN ('', 'No Result')
            GROUP BY winner
        ) w ON t.team = w.team
        ORDER BY win_percentage DESC
    """)
    engine = get_engine()
    with engine.connect() as conn:
        return pd.read_sql_query(query, conn)


# ─── 4. Toss Impact Analysis ─────────────────────────────────────────────────

def toss_impact_analysis() -> pd.DataFrame:
    """
    Returns toss decision breakdown:
    - How many times each decision (bat/field) was made
    - How often the toss winner also won the match
    """
    query = text("""
        SELECT
            toss_decision,
            COUNT(*) AS total_matches,
            SUM(CASE WHEN toss_winner = winner THEN 1 ELSE 0 END) AS toss_and_match_wins,
            ROUND(
                SUM(CASE WHEN toss_winner = winner THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1
            ) AS win_pct
        FROM matches
        WHERE winner IS NOT NULL AND winner NOT IN ('', 'No Result')
        GROUP BY toss_decision
    """)
    engine = get_engine()
    with engine.connect() as conn:
        return pd.read_sql_query(query, conn)


# ─── 5. Top Player of Match Winners ──────────────────────────────────────────

def top_player_of_match(top_n: int = 15) -> pd.DataFrame:
    """Returns the top N players by POTM award count."""
    query = text("""
        SELECT player_of_match AS player, COUNT(*) AS awards
        FROM matches
        WHERE player_of_match IS NOT NULL
          AND player_of_match NOT IN ('', 'Unknown')
        GROUP BY player_of_match
        ORDER BY awards DESC
        LIMIT :top_n
    """)
    engine = get_engine()
    with engine.connect() as conn:
        return pd.read_sql_query(query, conn, params={"top_n": top_n})


# ─── 6. Season-wise Champions ────────────────────────────────────────────────

def season_wise_champions() -> pd.DataFrame:
    """
    Derives each season's champion as the winner of the last match played.
    Uses a subquery with MAX(date) grouped by season.
    """
    query = text("""
        SELECT m.season, m.winner AS champion
        FROM matches m
        INNER JOIN (
            SELECT season, MAX(date) AS last_match_date
            FROM matches
            GROUP BY season
        ) last ON m.season = last.season AND m.date = last.last_match_date
        WHERE m.winner IS NOT NULL AND m.winner NOT IN ('', 'No Result')
        ORDER BY m.season
    """)
    engine = get_engine()
    with engine.connect() as conn:
        return pd.read_sql_query(query, conn)


# ─── 7. Season Match Count ───────────────────────────────────────────────────

def season_match_count() -> pd.DataFrame:
    """Returns total matches played per season."""
    query = text("""
        SELECT season, COUNT(*) AS matches
        FROM matches
        GROUP BY season
        ORDER BY season
    """)
    engine = get_engine()
    with engine.connect() as conn:
        return pd.read_sql_query(query, conn)


# ─── 8. Venue Stats ──────────────────────────────────────────────────────────

def venue_stats(top_n: int = 12) -> pd.DataFrame:
    """Returns top N venues by number of matches hosted."""
    query = text("""
        SELECT venue, city, COUNT(*) AS matches_hosted
        FROM matches
        GROUP BY venue, city
        ORDER BY matches_hosted DESC
        LIMIT :top_n
    """)
    engine = get_engine()
    with engine.connect() as conn:
        return pd.read_sql_query(query, conn, params={"top_n": top_n})


# ─── 9. Head-to-Head Record ──────────────────────────────────────────────────

def head_to_head(team_a: str, team_b: str) -> pd.DataFrame:
    """Returns match win counts between two specific teams."""
    query = text("""
        SELECT winner, COUNT(*) AS wins
        FROM matches
        WHERE
            (team1 = :team_a AND team2 = :team_b)
            OR (team1 = :team_b AND team2 = :team_a)
        GROUP BY winner
    """)
    engine = get_engine()
    with engine.connect() as conn:
        return pd.read_sql_query(query, conn, params={"team_a": team_a, "team_b": team_b})


# ─── Quick test (run directly to verify queries) ─────────────────────────────

if __name__ == "__main__":
    print("=== Most Successful Teams ===")
    print(most_successful_teams().head(5))

    print("\n=== Win Percentages ===")
    print(team_win_percentage().head(5))

    print("\n=== Toss Impact ===")
    print(toss_impact_analysis())

    print("\n=== Top 5 POTM ===")
    print(top_player_of_match(5))

    print("\n=== Season Champions ===")
    print(season_wise_champions())
