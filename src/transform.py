import pandas as pd
from src.logger import get_logger

logger = get_logger(__name__)

def transform_weather(df: pd.DataFrame) -> pd.DataFrame:
    """Cleans and standardizes raw weather data."""
    if df.empty:
        logger.warning("Received empty weather DataFrame.")
        return df

    clean_df = df.copy()
    clean_df["city"] = clean_df["city"].str.strip().str.title()
    clean_df["temperature_c"] = pd.to_numeric(clean_df["temperature_c"], errors="coerce")
    clean_df["humidity_pct"] = pd.to_numeric(clean_df["humidity_pct"], errors="coerce")
    clean_df["wind_speed_kmh"] = pd.to_numeric(clean_df["wind_speed_kmh"], errors="coerce")
    clean_df["fetched_at"] = pd.to_datetime(clean_df["fetched_at"]).dt.strftime("%Y-%m-%d %H:%M:%S")

    clean_df = clean_df.dropna(subset=["city", "temperature_c"])
    logger.info(f"Transformed {len(clean_df)} weather records.")
    return clean_df


def transform_market(df: pd.DataFrame) -> pd.DataFrame:
    """Cleans, rounds, and standardizes raw crypto/market data."""
    if df.empty:
        logger.warning("Received empty market DataFrame.")
        return df

    clean_df = df.copy()
    clean_df["asset"] = clean_df["asset"].str.strip().str.lower()
    clean_df["price_inr"] = pd.to_numeric(clean_df["price_inr"], errors="coerce").round(2)
    clean_df["price_usd"] = pd.to_numeric(clean_df["price_usd"], errors="coerce").round(2)
    clean_df["change_24h_pct"] = pd.to_numeric(clean_df["change_24h_pct"], errors="coerce").round(2)
    clean_df["fetched_at"] = pd.to_datetime(clean_df["fetched_at"]).dt.strftime("%Y-%m-%d %H:%M:%S")

    clean_df = clean_df.dropna(subset=["asset", "price_inr", "price_usd"])
    logger.info(f"Transformed {len(clean_df)} market records.")
    return clean_df