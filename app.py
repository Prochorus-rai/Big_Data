import streamlit as st
import pandas as pd
import sqlite3
import os

# Page Config
st.set_page_config(page_title="Transport Analytics", layout="wide")

st.title("🚌 Clarkes of London: Big Data Transport Dashboard")
st.write("University of West London (UWL) Shuttle Service Analysis")

# 1. Load Data from SQL (Requirement 2)
if os.path.exists('transport_data.db'):
    conn = sqlite3.connect('transport_data.db')
    df_stops = pd.read_sql_query("SELECT * FROM Stops", conn)
    df_journeys = pd.read_sql_query("SELECT * FROM Journeys", conn)
    conn.close()

    # Layout: Two Columns
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📍 Service Stop Points")
        st.dataframe(df_stops, use_container_width=True)

    with col2:
        st.subheader("🕒 Scheduled Departures")
        st.write(f"Showing {len(df_journeys)} total journeys.")
        st.dataframe(df_journeys, use_container_width=True)

    # 2. Display the Prediction Chart (Requirement 3)
    st.divider()
    st.subheader("🧠 Machine Learning: Delay Prediction")
    if os.path.exists('delay_prediction.png'):
        st.image('delay_prediction.png', caption="Linear Regression Model: Predicted Delay vs. Time of Day")
    else:
        st.warning("Prediction chart not found. Run 'python analytics.py' first.")

else:
    st.error("Database not found! Please run 'python ingest.py' first.")