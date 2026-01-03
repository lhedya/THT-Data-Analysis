import streamlit as st
import pandas as pd
import plotly.express as px

# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(
    page_title="Zomato Delivery Performance Dashboard",
    page_icon="🍔",
    layout="wide"
)

# ==============================
# LOAD DATA
# ==============================
@st.cache_data
def load_data():
    df = pd.read_csv("zomato_dataset.csv")
    df['Order_Date'] = pd.to_datetime(df['Order_Date'], errors='coerce')
    return df

df = load_data()

# ==============================
# SIDEBAR FILTER
# ==============================
st.sidebar.header("🔎 Filter Data")

date_range = st.sidebar.date_input(
    "Select Order Date Range",
    [df['Order_Date'].min(), df['Order_Date'].max()]
)

city = st.sidebar.multiselect(
    "Select City",
    options=df['City'].dropna().unique(),
    default=df['City'].dropna().unique()
)

traffic = st.sidebar.multiselect(
    "Select Traffic Density",
    options=df['Road_traffic_density'].dropna().unique(),
    default=df['Road_traffic_density'].dropna().unique()
)

# ==============================
# APPLY FILTER
# ==============================
filtered_df = df[
    (df['Order_Date'] >= pd.to_datetime(date_range[0])) &
    (df['Order_Date'] <= pd.to_datetime(date_range[1])) &
    (df['City'].isin(city)) &
    (df['Road_traffic_density'].isin(traffic))
]

# ==============================
# TITLE
# ==============================
st.title("🍕 Zomato Delivery Performance Insights")
st.markdown("End-to-End Delivery Operations Analysis using Streamlit")

# ==============================
# KPI METRICS
# ==============================
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "📦 Total Delivery Orders",
    f"{filtered_df.shape[0]:,}"
)

col2.metric(
    "🛵 Active Delivery Partners",
    filtered_df['Delivery_person_ID'].nunique()
)

col3.metric(
    "⏱ Average Delivery Time (min)",
    round(filtered_df['Time_taken (min)'].mean(), 2)
)

col4.metric(
    "⭐ Average Rating",
    round(filtered_df['Delivery_person_Ratings'].mean(), 2)
)

st.markdown("---")

# ==============================
# DELIVERY TREND
# ==============================
st.subheader("📈 Delivery Trend Over Time")

trend = (
    filtered_df
    .groupby(filtered_df['Order_Date'].dt.date)
    .size()
    .reset_index(name="Total Orders")
)

fig_trend = px.line(
    trend,
    x="Order_Date",
    y="Total Orders",
    markers=True
)

st.plotly_chart(fig_trend, use_container_width=True)

# ==============================
# TRAFFIC ANALYSIS
# ==============================
st.subheader("🚦 Delivery Time by Traffic Density")

traffic_time = (
    filtered_df
    .groupby('Road_traffic_density')['Time_taken (min)']
    .mean()
    .reset_index()
)

fig_traffic = px.bar(
    traffic_time,
    x='Road_traffic_density',
    y='Time_taken (min)',
    text_auto=True
)

st.plotly_chart(fig_traffic, use_container_width=True)

# ==============================
# WEATHER ANALYSIS
# ==============================
st.subheader("🌦 Delivery Time by Weather Conditions")

weather_time = (
    filtered_df
    .groupby('Weather_conditions')['Time_taken (min)']
    .mean()
    .reset_index()
)

fig_weather = px.bar(
    weather_time,
    x='Weather_conditions',
    y='Time_taken (min)',
    text_auto=True
)

st.plotly_chart(fig_weather, use_container_width=True)

# ==============================
# SCATTER RELATIONSHIP
# ==============================
st.subheader("🔗 Relationship Between Delivery Time & Ratings")

fig_scatter = px.scatter(
    filtered_df,
    x='Time_taken (min)',
    y='Delivery_person_Ratings',
    opacity=0.6,
)

st.plotly_chart(fig_scatter, use_container_width=True)

# ==============================
# DATA PREVIEW
# ==============================
with st.expander("📄 View Raw Data"):
    st.dataframe(filtered_df)
