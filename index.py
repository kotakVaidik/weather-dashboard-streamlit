import streamlit as st
import pandas as pd
import requests
import os
from datetime import datetime
import plotly.express as px


API_KEY = os.getenv("API_KEY")  
CSV_FILE = "weather_data.csv"

# -----------------------------
# CLEAN CSV FILE
# -----------------------------
def clean_csv_file():
    """Clean CSV by removing duplicate headers and fixing column names."""
    if not os.path.exists(CSV_FILE):
        return

    with open(CSV_FILE, "r") as file:
        lines = file.readlines()

    if not lines:
        return

    header = lines[0].strip()
    cleaned_lines = [lines[0]]

    for line in lines[1:]:
        if line.strip() != header:
            cleaned_lines.append(line)

    with open(CSV_FILE, "w") as file:
        file.writelines(cleaned_lines)

    # Fix column names with pandas
    df = pd.read_csv(CSV_FILE)

    df.rename(columns={
        "Temprature": "Temperature",
        "Teampreature": "Temperature",
        "Humidty": "Humidity",
        "wind_Speed": "Wind_Speed",
        "Data": "Date"
    }, inplace=True)

    df = df.loc[:, ~df.columns.duplicated()]  
    df.to_csv(CSV_FILE, index=False)

# FETCH WEATHER DATA

def fetch_weather(city_name):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city_name,
        "appid": API_KEY,
        "units": "metric"
    }
    response = requests.get(url, params=params)

    if response.status_code == 200:
        data = response.json()
        return {
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "City": city_name,
            "Temperature": data["main"]["temp"],
            "Feels_Like": data["main"]["feels_like"],
            "Humidity": data["main"]["humidity"],
            "Description": data["weather"][0]["description"].title(),
            "Wind_Speed": data["wind"]["speed"]
        }
    return None

# -----------------------------
# SAVE WEATHER DATA
# -----------------------------
def save_weather_data(new_data):
    df_new = pd.DataFrame([new_data])
    df_new.to_csv(CSV_FILE, mode='a', header=not os.path.exists(CSV_FILE), index=False)

# -----------------------------
# LOAD WEATHER DATA
# -----------------------------
def load_weather_data():
    if not os.path.exists(CSV_FILE):
        return pd.DataFrame()

    clean_csv_file()

   
    df = pd.read_csv(CSV_FILE, parse_dates=["Date"])

    if df.columns.duplicated().any():
        df = df.loc[:, ~df.columns.duplicated()]

    return df

# -----------------------------
# STREAMLIT APP
# -----------------------------
st.set_page_config(page_title="Weather Dashboard", layout="wide")
st.title("🌞 Weather Dashboard")

# Input city
city_name = st.text_input("Enter City Name (e.g., Ahmedabad, London, Mumbai):")

if st.button("Get Weather"):
    if city_name.strip():
        weather = fetch_weather(city_name.strip())
        if weather:
            save_weather_data(weather)
            st.success(f"Weather Data for {city_name} fetched successfully!")
        else:
            st.error("Could not fetch weather data. Please check the city name or API key.")
    else:
        st.warning("Please enter a valid city name.")

# Load data and display
df = load_weather_data()

if not df.empty:
    # Show latest weather info
    latest_weather = df.iloc[-1]

    st.subheader("📍 Current Weather")
    st.write(f"**Temperature:** {latest_weather['Temperature']}°C")
    st.write(f"**Feels Like:** {latest_weather['Feels_Like']}°C")
    st.write(f"**Humidity:** {latest_weather['Humidity']}%")
    st.write(f"**Description:** {latest_weather['Description']}")
    st.write(f"**Wind Speed:** {latest_weather['Wind_Speed']} m/s")

    
    st.subheader("📊 Weather Data History")
    st.dataframe(df)

    # -----------------------------
    # FIXED PLOTLY CHART
    # -----------------------------
    fig = px.line(
        df.sort_values(by="Date"),  # Ensure data is sorted by Date
        x="Date",
        y="Temperature",
        color="City",
        markers=True,
        title="Temperature Over Time"
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Temperature (°C)",
        xaxis=dict(type='date'),  # Force proper date format
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("No weather data available yet. Please fetch some data first.")
