import pandas as pd
import sqlite3
import os

def run_etl():
    print("Starting IPL Data Cleanup...")
    
    # 1. Load Data
    raw_csv = "data/raw/matches.csv"
    if not os.path.exists(raw_csv):
        print(f"Error: {raw_csv} not found!")
        return
        
    df = pd.read_csv(raw_csv)
    
    # 2. Basic Cleaning
    # Fill missing values
    df["city"] = df["city"].fillna("Unknown")
    df["winner"] = df["winner"].fillna("No Result")
    df["player_of_match"] = df["player_of_match"].fillna("Unknown")
    
    # Standardize team names (Modernize them)
    name_changes = {
        "Rising Pune Supergiant": "Rising Pune Supergiants",
        "Delhi Daredevils": "Delhi Capitals",
        "Kings XI Punjab": "Punjab Kings"
    }
    df.replace(name_changes, inplace=True)
    
    # Ensure date is correct
    df["date"] = pd.to_datetime(df["date"])
    
    # 3. Save to Database
    # Create data folder if it doesn't exist
    os.makedirs("data", exist_ok=True)
    
    db_path = "data/iplytics.db"
    conn = sqlite3.connect(db_path)
    df.to_sql("matches", conn, if_exists="replace", index=False)
    conn.close()
    
    print(f"Success! Cleaned {len(df)} matches and saved to {db_path}")

if __name__ == "__main__":
    run_etl()
