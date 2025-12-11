import requests
import pandas as pd
from pathlib import Path

# -----------------------------------
# Constants (public API without key)
# -----------------------------------
# Open-Meteo hourly weather data for Berlin
WEATHER_API = (
    "https://api.open-meteo.com/v1/forecast?"
    "latitude=52.52&longitude=13.41&hourly=temperature_2m,windspeed_10m"
)

# -----------------------------------
# Paths
# -----------------------------------
BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

RAW_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# -----------------------------------
# Extract
# -----------------------------------
response = requests.get(WEATHER_API)

if response.status_code != 200:
    raise RuntimeError(f"API request failed with status {response.status_code}")

data = response.json()

# Convert nested hourly data into DataFrame
df = pd.DataFrame({
    "time": data["hourly"]["time"],
    "temperature_2m": data["hourly"]["temperature_2m"],
    "windspeed_10m": data["hourly"]["windspeed_10m"]
})

# Save raw data
df.to_csv(RAW_DIR / "raw_weather.csv", index=False)

# -----------------------------------
# Transform
# -----------------------------------

# 1) Convert 'time' to datetime
df["time"] = pd.to_datetime(df["time"], errors="coerce")

# 2) Filter for daytime hours (08:00–20:00)
df_day = df[df["time"].dt.hour.between(8, 20)].copy()   # <-- fixed: .copy()

# 3) Create a new "feels_like" column
df_day["feels_like"] = df_day["temperature_2m"] - (df_day["windspeed_10m"] * 0.1)

# Clean up empty columns (optional, template consistency)
df_clean = df_day.replace("", pd.NA).dropna(axis=1, how="all")

# -----------------------------------
# Load
# -----------------------------------
df_clean.to_csv(PROCESSED_DIR / "output.csv", index=False)

print("ETL process completed successfully.")
print(f"Raw data saved to: {RAW_DIR / 'raw_weather.csv'}")
print(f"Processed data saved to: {PROCESSED_DIR / 'output.csv'}")