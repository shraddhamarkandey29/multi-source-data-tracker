# Multi-Source API Data Pipeline & Tracker
## Live Demo
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://multi-source-data-tracker-7bmsaeovuza5vcsyajvujm.streamlit.app)

- **Live Dashboard:** [Open Multi-Source Data Tracker](https://multi-source-data-tracker-7bmsaeovuza5vcsyajvujm.streamlit.app)
- **Automated Pipeline:** Runs every 6 hours via GitHub Actions (`.github/workflows/pipeline.yml`)
A modular, production-style Python ETL pipeline that extracts live Weather and Cryptocurrency market data from public REST APIs, transforms and validates the records using Pandas, and loads historical snapshots into a SQLite database with structured logging.

## Architecture

```text
Open-Meteo API (Weather) ──┐
                           ├──> Extract (requests) ──> Transform (pandas) ──> Load (SQLite)
CoinGecko API (Market)  ───┘                                                       │
                                                                                   ▼
                                                                           data/tracker.db
                                                                       (weather_logs, market_logs)
```

## Project Structure

```text
multi-source-data-tracker/
├── data/                  # SQLite database (ignored in Git)
├── logs/                  # Pipeline execution logs (ignored in Git)
├── src/
│   ├── logger.py          # Dual-handler structured logging (file + console)
│   ├── extract_weather.py # Open-Meteo live weather extractor
│   ├── extract_market.py  # CoinGecko live crypto price extractor
│   ├── transform.py       # Pandas cleaning, type casting & validation
│   └── load.py            # SQLite schema initialization & loader
├── main.py                # End-to-end ETL pipeline orchestrator
├── requirements.txt       # Project dependencies
└── .gitignore
```

## Tech Stack
* **Language:** Python 3
* **Libraries:** `requests`, `pandas`, `sqlite3`, `logging`
* **Database:** SQLite (`data/tracker.db`)

## How to Run Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/shraddhamarkandey29/multi-source-data-tracker.git
   cd multi-source-data-tracker
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   .\venv\Scripts\activate   # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the pipeline**
   ```bash
   python main.py
   ```
