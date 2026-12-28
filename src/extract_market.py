from datetime import datetime
import requests
import pandas as pd
from src.logger import get_logger

logger = get_logger(__name__)

def fetch_crypto_prices(coins: list[str] | None = None) -> pd.DataFrame:
    """Fetches live cryptocurrency prices in INR and USD from CoinGecko API."""
    if coins is None:
        coins = ["bitcoin", "ethereum"]

    ids = ",".join(coins)
    url = (
        f"https://api.coingecko.com/api/v3/simple/price"
        f"?ids={ids}&vs_currencies=inr,usd&include_24hr_change=true"
    )
    logger.info(f"Fetching market prices for: {ids}...")
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        fetched_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        records = []
        for coin in coins:
            if coin in data:
                records.append({
                    "asset": coin,
                    "price_inr": data[coin].get("inr"),
                    "price_usd": data[coin].get("usd"),
                    "change_24h_pct": data[coin].get("inr_24h_change"),
                    "fetched_at": fetched_at,
                })

        df = pd.DataFrame(records)
        logger.info(f"Successfully fetched {len(df)} market records.")
        return df
    except requests.RequestException as exc:
        logger.error(f"Market API request failed: {exc}")
        raise

if __name__ == "__main__":
    df = fetch_crypto_prices()
    print(df)