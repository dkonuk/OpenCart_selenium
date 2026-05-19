import requests
import pandas as pd


def save_historical_weather_to_csv(lat, lon, start_date, end_date, filename="historical_weather4.csv"):
    # API Endpoint for Historical Weather (Archive)
    url = "https://archive-api.open-meteo.com/v1/archive"

    # Parameters tailored to your request
    params = {
        "latitude": lat,
        "longitude": lon,
        "start_date": start_date,
        "end_date": end_date,
        "hourly": ["temperature_2m", "precipitation"],
        "timezone": "auto"
    }

    print(f"Fetching data from {start_date} to {end_date}...")

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()  # Check for HTTP errors

        data = response.json()
        hourly = data['hourly']

        # Create DataFrame
        df = pd.DataFrame({
            "timestamp": pd.to_datetime(hourly['time']),
            "temperature_celsius": hourly['temperature_2m'],
            "precipitation_mm": hourly['precipitation']
        })

        # Export to CSV
        df.to_csv(filename, index=False)
        print(f"Success! Data saved to {filename}")
        print(f"Total records retrieved: {len(df)}")

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")


# --- Configuration ---
LATITUDE = 38.9984
LONGITUDE = 36.6493
START = "2015-01-01"
END = "2026-04-20"

# Run the function
save_historical_weather_to_csv(LATITUDE, LONGITUDE, START, END)