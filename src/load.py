import os
import sqlite3
import pandas as pd
from src.logger import get_logger

logger = get_logger(__name__)
DB_PATH = "data/tracker.db"

def init_db(db_path: str = DB_PATH) -> None:
    """Creates SQLite database and required tables if they do not exist."""
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS weather_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT NOT NULL,
                temperature_c REAL NOT NULL,
                humidity_pct REAL,
                wind_speed_kmh REAL,
                fetched_at TEXT NOT NULL
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS market_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                asset TEXT NOT NULL,
                price_inr REAL NOT NULL,
                price_usd REAL NOT NULL,
                change_24h_pct REAL,
                fetched_at TEXT NOT NULL
            )
        """)
        conn.commit()
    logger.info(f"Database initialized at {db_path}")


def load_to_sqlite(df: pd.DataFrame, table_name: str, db_path: str = DB_PATH) -> None:
    """Appends a cleaned DataFrame to the specified SQLite table."""
    if df.empty:
        logger.warning(f"Skipping load for {table_name}: DataFrame is empty.")
        return

    init_db(db_path)
    try:
        with sqlite3.connect(db_path) as conn:
            df.to_sql(table_name, conn, if_exists="append", index=False)
        logger.info(f"Loaded {len(df)} rows into table '{table_name}'.")
    except sqlite3.Error as exc:
        logger.error(f"Database error while loading '{table_name}': {exc}")
        raise