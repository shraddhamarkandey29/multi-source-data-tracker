from src.extract_weather import fetch_weather
from src.extract_market import fetch_crypto_prices
from src.transform import transform_weather, transform_market
from src.load import load_to_sqlite
from src.logger import get_logger

logger = get_logger(__name__)

def run_pipeline() -> None:
    """Runs the end-to-end multi-source ETL pipeline."""
    logger.info("=== Starting Multi-Source ETL Pipeline ===")
    try:
        # 1. Extract
        raw_weather = fetch_weather(city="Indore")
        raw_market = fetch_crypto_prices(coins=["bitcoin", "ethereum"])

        # 2. Transform
        clean_weather = transform_weather(raw_weather)
        clean_market = transform_market(raw_market)

        # 3. Load
        load_to_sqlite(clean_weather, table_name="weather_logs")
        load_to_sqlite(clean_market, table_name="market_logs")

        logger.info("=== Pipeline Completed Successfully ===")
    except Exception as exc:
        logger.error(f"Pipeline failed: {exc}")
        raise

if __name__ == "__main__":
    run_pipeline()