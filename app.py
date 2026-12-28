import os
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from main import run_pipeline

DB_PATH = "data/tracker.db"
LOG_PATH = "logs/pipeline.log"

# 1. Page Configuration
st.set_page_config(
    page_title="Multi-Source Data Tracker",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 2. Custom CSS (Works smoothly in both Light & Dark mode)
st.markdown("""
    <style>
    .main-header {
        background: linear-gradient(135deg, #0F172A 0%, #1D4ED8 100%);
        padding: 1.6rem 2rem;
        border-radius: 14px;
        color: #FFFFFF;
        margin-bottom: 1.5rem;
        box-shadow: 0 6px 18px rgba(15, 23, 42, 0.25);
    }
    .main-header h1 {
        margin: 0;
        font-size: 2rem;
        font-weight: 700;
        color: #FFFFFF;
    }
    .main-header p {
        margin: 0.35rem 0 0 0;
        color: #CBD5E1;
        font-size: 0.95rem;
    }
    div[data-testid="stMetric"] {
        border: 1px solid rgba(148, 163, 184, 0.35);
        padding: 1rem 1.2rem;
        border-radius: 12px;
        background: rgba(59, 130, 246, 0.05);
    }
    </style>
""", unsafe_allow_html=True)

# 3. Header Banner
st.markdown("""
    <div class="main-header">
        <h1>📊 Multi-Source API Data Pipeline & Tracker</h1>
        <p>Live Weather (Open-Meteo) & Crypto Market (CoinGecko) ETL Monitoring Dashboard</p>
    </div>
""", unsafe_allow_html=True)

# 4. Sidebar Controls
with st.sidebar:
    st.header("⚙️ Pipeline Controls")
    st.write("Trigger the live ETL pipeline to fetch, transform, and store fresh data into SQLite.")
    if st.button("🚀 Run Pipeline Now", type="primary", use_container_width=True):
        with st.spinner("Extracting & loading live data..."):
            run_pipeline()
        st.success("Pipeline completed successfully!")
        st.rerun()

    st.divider()
    st.subheader("📌 Architecture")
    st.caption("• **Weather:** Open-Meteo API (Indore)")
    st.caption("• **Market:** CoinGecko API (BTC, ETH)")
    st.caption("• **Storage:** SQLite (`data/tracker.db`)")
    st.caption("• **Logs:** `logs/pipeline.log`")


def load_table(table_name: str) -> pd.DataFrame:
    if not os.path.exists(DB_PATH):
        return pd.DataFrame()
    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql_query(f"SELECT * FROM {table_name} ORDER BY id DESC", conn)


weather_df = load_table("weather_logs")
market_df = load_table("market_logs")

if weather_df.empty and market_df.empty:
    st.warning("Abhi database mein koi data nahi hai. Sidebar se **🚀 Run Pipeline Now** par click karo.")
    st.stop()

# 5. Top KPI Row
k1, k2, k3, k4 = st.columns(4)
if not weather_df.empty:
    latest_w = weather_df.iloc[0]
    k1.metric("🌤️ Indore Temp", f"{latest_w['temperature_c']}°C")
    k2.metric("💧 Humidity", f"{latest_w['humidity_pct']}%")
if not market_df.empty:
    btc = market_df[market_df["asset"] == "bitcoin"].head(1)
    eth = market_df[market_df["asset"] == "ethereum"].head(1)
    if not btc.empty:
        k3.metric("₿ Bitcoin (INR)", f"₹{btc.iloc[0]['price_inr']:,.0f}", f"{btc.iloc[0]['change_24h_pct']}%")
    if not eth.empty:
        k4.metric("Ξ Ethereum (INR)", f"₹{eth.iloc[0]['price_inr']:,.0f}", f"{eth.iloc[0]['change_24h_pct']}%")

st.write("")

# 6. Tabs for Clean Layout
tab1, tab2, tab3 = st.tabs(["📈 Trends & Charts", "🗄️ Database Tables", "📝 Pipeline Logs"])

with tab1:
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("🌡️ Temperature History (°C)")
        if not weather_df.empty:
            w_chart = weather_df.sort_values("id")
            fig1, ax1 = plt.subplots(figsize=(6, 3.5))
            ax1.plot(w_chart["fetched_at"], w_chart["temperature_c"], marker="o", color="#3B82F6", linewidth=2)
            ax1.set_xlabel("Time")
            ax1.set_ylabel("Temperature (°C)")
            ax1.grid(True, linestyle="--", alpha=0.5)
            plt.xticks(rotation=30, ha="right", fontsize=8)
            plt.tight_layout()
            st.pyplot(fig1)
        else:
            st.info("No weather records yet.")
    with c2:
        st.subheader("💰 Crypto Price Comparison (INR)")
        if not market_df.empty:
            m_pivot = market_df.pivot_table(index="fetched_at", columns="asset", values="price_inr", aggfunc="last")
            fig2, ax2 = plt.subplots(figsize=(6, 3.5))
            m_pivot.plot(kind="bar", ax=ax2, color=["#F59E0B", "#6366F1"])
            ax2.set_xlabel("Time")
            ax2.set_ylabel("Price (INR)")
            ax2.grid(axis="y", linestyle="--", alpha=0.5)
            plt.xticks(rotation=30, ha="right", fontsize=8)
            plt.tight_layout()
            st.pyplot(fig2)
        else:
            st.info("No market records yet.")

with tab2:
    t1, t2 = st.columns(2)
    with t1:
        st.subheader("Weather Logs")
        st.dataframe(weather_df, width="stretch", hide_index=True)
    with t2:
        st.subheader("Market Logs")
        st.dataframe(market_df, width="stretch", hide_index=True)

with tab3:
    st.subheader("Live Execution Logs (`logs/pipeline.log`)")
    if os.path.exists(LOG_PATH):
        with open(LOG_PATH, "r", encoding="utf-8") as f:
            logs = "".join(f.readlines()[-30:])
        st.code(logs, language="text")
    else:
        st.info("No log file found yet.")