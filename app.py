import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
from config import DB_PATH
from fetch_data import  fetch_weather, store_weather

# Ensure table exists


# Fetch latest weather and store (runs when page loads)
try:
    store_weather(fetch_weather())
except Exception as e:
    st.error(f"⚠ Unable to fetch live weather: {e}")

st.set_page_config(page_title="Weather Dashboard", layout="wide")
st.title("🌦 Live Weather Dashboard (Auto-Updating)")

# Connect to database
conn = sqlite3.connect(DB_PATH)

# Query all data
df = pd.read_sql_query("SELECT * FROM weather_data ORDER BY datetime DESC", conn)

if not df.empty:
    st.subheader("📌 Latest Weather Data")
    st.write(df.head(1))  # Show latest

    st.subheader("🌡 Temperature Trends")
    fig = px.line(df, x="datetime", y="temp", title="Temperature Over Time")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("💧 Humidity Trends")
    fig2 = px.line(df, x="datetime", y="humidity", title="Humidity Over Time")
    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("📊 Average Temperature by Day")
    daily_avg = pd.read_sql_query("""
        SELECT DATE(datetime) as date, AVG(temp) as avg_temp
        FROM weather_data
        GROUP BY DATE(datetime)
        ORDER BY date ASC
    """, conn)
    st.bar_chart(daily_avg.set_index("date"))
else:
    st.warning("No data available. Please refresh.")

conn.close()
