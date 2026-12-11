
import requests
import pandas as pd

url = "https://power.larc.nasa.gov/api/temporal/hourly/point"

params = {
    "parameters": "ALLSKY_SFC_SW_DWN,ALLSKY_SFC_SW_DNI,ALLSKY_SFC_SW_DIFF",
    "community": "RE",
    "longitude": 67.0011,
    "latitude": 24.8607,
    "start": "20250101",
    "end": "20251231",
    "format": "JSON",
    "time-standard": "UTC"
}

# NASA API request
response = requests.get(url, params=params, timeout=60)

# Check response
response.raise_for_status()

result = response.json()

# Extract data
solar_data = result["properties"]["parameter"]

# Convert into DataFrame
df = pd.DataFrame(solar_data)

# Rename columns
df.rename(columns={
    "ALLSKY_SFC_SW_DWN": "GHI",
    "ALLSKY_SFC_SW_DNI": "DNI",
    "ALLSKY_SFC_SW_DIFF": "DHI"
}, inplace=True)

# Convert timestamp to Pakistan time
df.index = pd.to_datetime(
    df.index,
    format="%Y%m%d%H",
    utc=True
).tz_convert("Asia/Karachi")

df.index.name = "timestamp"

# Handle missing values
df.replace(-999, pd.NA, inplace=True)

# Save CSV
df.to_csv("irradiance.csv")

print("NASA data downloaded successfully!")
print(df.head())

print("Total records:", len(df))
print("Missing values:")
print(df.isna().sum())
