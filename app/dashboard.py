import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import os

# --- Page Setup ---
st.set_page_config(page_title="IPL Data Dashboard", layout="wide")

st.title("🏏 IPL Match Analysis")
st.markdown("A simple data project using Python, Pandas, and Streamlit.")

# --- Load Data from SQLite ---
@st.cache_data
def load_data():
    db_path = "data/iplytics.db"
    if not os.path.exists(db_path):
        st.error("Database not found. Please run: python scripts/etl_process.py")
        return pd.DataFrame()
        
    conn = sqlite3.connect(db_path)
    df = pd.read_sql("SELECT * FROM matches", conn)
    conn.close()
    return df

df_all = load_data()

if not df_all.empty:
    # --- Sidebar Filters ---
    st.sidebar.header("Filters")
    seasons = sorted(df_all["season"].unique())
    selected_season = st.sidebar.multiselect("Select Season", seasons, default=seasons)
    
    # Apply Filters
    df = df_all[df_all["season"].isin(selected_season)]

    # --- Top Metrics ---
    m1, m2, m3 = st.columns(3)
    m1.metric("Total Matches", len(df))
    m2.metric("Total Seasons", df["season"].nunique())
    m3.metric("Cities Hosted", df["city"].nunique())

    # --- Analysis Tabs ---
    tab1, tab2, tab3 = st.tabs(["🏆 Team Stats", "⭐ Highlights", "📋 View Data"])

    with tab1:
        st.subheader("Match Wins by Team")
        # Simple Pandas logic: count wins and plot
        win_counts = df["winner"].value_counts().reset_index()
        win_counts.columns = ["Team", "Wins"]
        
        # Remove 'No Result' for the chart
        win_counts = win_counts[win_counts["Team"] != "No Result"]
        
        fig = px.bar(win_counts, x="Team", y="Wins", color="Wins", color_continuous_scale="Viridis")
        st.plotly_chart(fig, width="stretch")

    with tab2:
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Top Match Winners (POTM)")
            top_players = df["player_of_match"].value_counts().head(10).reset_index()
            top_players.columns = ["Player", "Awards"]
            fig_players = px.bar(top_players, x="Awards", y="Player", orientation='h', color="Awards")
            st.plotly_chart(fig_players, width="stretch")
            
        with col2:
            st.subheader("Toss Decisions")
            toss_counts = df["toss_decision"].value_counts().reset_index()
            toss_counts.columns = ["Decision", "Count"]
            fig_toss = px.pie(toss_counts, names="Decision", values="Count", hole=0.3)
            st.plotly_chart(fig_toss, width="stretch")

    with tab3:
        st.subheader("Raw Match Data")
        st.dataframe(df, width="stretch")
        
        # Download button
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button("Download Data as CSV", data=csv, file_name="ipl_matches.csv", mime="text/csv")

else:
    st.info("No data available. Run the ETL script to populate the database.")
