# Weather Dashboard

## Overview
A Streamlit-based weather dashboard application that fetches real-time weather data using the OpenWeather API and stores it in a CSV file for historical tracking.

## Features
- Fetch current weather data from any city
- Display temperature, humidity, wind speed, and weather description
- Store weather history in CSV
- Visualize temperature trends over time with interactive charts
- Clean and fix CSV data automatically

## Tech Stack
- Python
- Streamlit
- Pandas
- Plotly
- Requests
- OpenWeather API

## Installation
```bash
pip install -r requirements.txt
```

## Setup
1. Get a free API key from [OpenWeatherMap](https://openweathermap.org/api)
2. Replace `API_KEY` in `index.py` with your actual API key

## Run
```bash
streamlit run index.py
```

## Usage
1. Enter a city name in the input field
2. Click "Get Weather" to fetch current weather data
3. View the latest weather information and historical data
4. Check the temperature trend chart to see patterns over time
