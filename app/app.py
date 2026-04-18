import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest

st.set_page_config(page_title="Climate Trend Analyzer", layout="wide")

st.title("🌍 Climate Trend Analyzer Dashboard")

# Load Data
@st.cache_data
def load_data():
    df = pd.read_csv("data/climate_data.csv", parse_dates=['date'])
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("Filters")

year_range = st.sidebar.slider(
    "Select Year Range",
    int(df['year'].min()),
    int(df['year'].max()),
    (2015, 2023)
)

df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# Show dataset
st.subheader("📊 Dataset Preview")
st.dataframe(df.head())

# Temperature Trend
st.subheader("🌡 Temperature Trend")

yearly_temp = df.groupby('year')['temperature'].mean()

fig1, ax1 = plt.subplots()
yearly_temp.plot(ax=ax1)
ax1.set_title("Yearly Temperature Trend")

st.pyplot(fig1)

# Rainfall Trend
st.subheader("🌧 Rainfall Trend")

yearly_rain = df.groupby('year')['rainfall'].mean()

fig2, ax2 = plt.subplots()
yearly_rain.plot(ax=ax2)
ax2.set_title("Yearly Rainfall Trend")

st.pyplot(fig2)

# Monthly Seasonality
st.subheader("📅 Monthly Seasonality")

monthly_avg = df.groupby('month')['temperature'].mean()

fig3, ax3 = plt.subplots()
monthly_avg.plot(kind='bar', ax=ax3)
ax3.set_title("Average Monthly Temperature")

st.pyplot(fig3)

# Anomaly Detection
st.subheader("🔴 Anomaly Detection")

model = IsolationForest(contamination=0.02, random_state=42)
df['anomaly'] = model.fit_predict(df[['temperature']])

normal = df[df['anomaly'] == 1]
anomalies = df[df['anomaly'] == -1]

fig4, ax4 = plt.subplots()
ax4.plot(normal['date'], normal['temperature'], label="Normal")
ax4.scatter(anomalies['date'], anomalies['temperature'], color='red', label="Anomaly")
ax4.legend()
ax4.set_title("Temperature Anomalies")

st.pyplot(fig4)

# Insights Section
st.subheader("📌 Insights")

st.write(f"Average Temperature: {df['temperature'].mean():.2f}")
st.write(f"Max Temperature: {df['temperature'].max():.2f}")
st.write(f"Total Anomalies Detected: {len(anomalies)}")