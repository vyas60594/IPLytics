# Database Configuration
# ----------------------
# Local SQLite configuration for the IPLytics project.
# This is beginner-friendly and requires no server setup.

import os

# Path to the SQLite database file
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "iplytics.db")

# SQLAlchemy connection URL
DB_URL = f"sqlite:///{DB_PATH}"
