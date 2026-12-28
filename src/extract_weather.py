from datetime import datetime
import requests
import pandas as pd
from src.logger import get_logger

logger = get_logger(__name__)

def fetch_weather(city: str = "Indore", lat: float = 22.7196, lon: float = 75.8577) -> pd.DataFrame:
    """Fetches live weather metrics from the Open-Meteo API."""
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        f"&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
    )
    logger.info(f"Fetching weather data for {city}...")
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()["current"]

        record = {
            "city": city,
            "temperature_c": data["temperature_2m"],
            "humidity_pct": data["relative_humidity_2m"],
            "wind_speed_kmh": data["wind_speed_10m"],
            "fetched_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
        logger.info(f"Successfully fetched weather for {city}: {record['temperature_c']}°C")
        return pd.DataFrame([record])
    except requests.RequestException as exc:
        logger.error(f"Weather API request failed for {city}: {exc}")
        raise

if __name__ == "__main__":
    df = fetch_weather()
    print(df)