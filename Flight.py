from pathlib import Path
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(layout="wide")
st.title("✈️ Flight Dataset - Exploratory Data Analysis")
DATA_PATH = Path(__file__).resolve().parent / "data" / "flights.csv"


# --- Load Data ---
@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH, dtype={"AIRLINE": "category"})
    df['DATE'] = pd.to_datetime(df[['YEAR', 'MONTH', 'DAY']], errors='coerce')
    return df

if not DATA_PATH.is_file():
    st.info("Download the 2015 flights.csv from Kaggle and place it in data/ beside this application.")
    st.link_button("Open dataset", "https://www.kaggle.com/datasets/usdot/flight-delays")
    st.stop()
try:
    df = load_data()
    required = {'AIRLINE', 'ARRIVAL_DELAY', 'CANCELLED', 'AIR_SYSTEM_DELAY', 'SECURITY_DELAY', 'AIRLINE_DELAY', 'LATE_AIRCRAFT_DELAY', 'WEATHER_DELAY'}
    missing = required - set(df.columns)
    if missing:
        raise ValueError("Missing columns: " + ", ".join(sorted(missing)))
except (ValueError, OSError, KeyError) as error:
    st.error("Unable to load flight data: " + str(error))
    st.stop()
st.success("Data loaded successfully!")

# --- Show basic info ---
st.subheader("📊 Dataset Overview")
st.write(df.head())

st.markdown("**Shape:**")
st.write(df.shape)

st.markdown("**Column Data Types:**")
st.write(df.dtypes.astype(str))

# --- Missing Values ---
st.subheader("❗ Missing Values")
missing = df.isnull().sum()
missing = missing[missing > 0].sort_values(ascending=False)
st.write(missing)


# --- Average Delay by Airline ---
st.subheader("🛫 Average Arrival Delay by Airline")
airline_delay = df.groupby('AIRLINE')['ARRIVAL_DELAY'].mean().sort_values()
fig2, ax2 = plt.subplots(figsize=(10,5))
airline_delay.plot(kind='bar', ax=ax2)
ax2.set_ylabel("Avg Arrival Delay (minutes)")
st.pyplot(fig2)
plt.close(fig2)

# --- Daily Flight Count ---
st.subheader("📅 Flights per Day")
flights_per_day = df.groupby('DATE').size()
fig3, ax3 = plt.subplots(figsize=(12, 4))
flights_per_day.plot(ax=ax3)
ax3.set_title("Number of Flights per Day")
ax3.set_ylabel("Number of Flights")
st.pyplot(fig3)
plt.close(fig3)

# --- Delay Causes ---
st.subheader("🔍 Delay Cause Analysis")
delay_cols = ['AIR_SYSTEM_DELAY', 'SECURITY_DELAY', 'AIRLINE_DELAY', 'LATE_AIRCRAFT_DELAY', 'WEATHER_DELAY']
st.caption('Mean recorded minutes per cause among non-missing observations; not a share of all flights or total delays.')
avg_delays = df[delay_cols].mean().sort_values()
fig4, ax4 = plt.subplots()
avg_delays.plot(kind='barh', ax=ax4)
ax4.set_title("Average Delay Time by Cause (minutes)")
st.pyplot(fig4)
plt.close(fig4)


# --- Flight Cancellation Breakdown ---
st.subheader("🚫 Cancellation Analysis")
counts = df['CANCELLED'].value_counts().reindex([0, 1], fill_value=0)
labels = ['Not Cancelled', 'Cancelled']
percents = counts / counts.sum() * 100

# Show text
for l, p in zip(labels, percents): st.write(f"**{l}**: {p:.2f}%")

# Show pie chart
fig6, ax6 = plt.subplots()
ax6.pie(counts, labels=labels, autopct='%1.1f%%', startangle=90, colors=['#66b3ff', '#ff6666'])
ax6.axis('equal')
st.pyplot(fig6)
plt.close(fig6)

