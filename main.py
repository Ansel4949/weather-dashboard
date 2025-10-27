# main.py - simple test script to fetch 5-day forecast and plot temps
import os
import sys
import datetime
from dotenv import load_dotenv
import requests
import matplotlib.pyplot as plt

load_dotenv() 

print("Loaded API key:", os.getenv("OPENWEATHER_API_KEY"))


API_KEY = os.getenv("OPENWEATHER_API_KEY")
if not API_KEY:
    print("Error: OPENWEATHER_API_KEY not found in environment. Add it to a .env file or environment variables.")
    sys.exit(1)

def fetch_forecast(city="Manila"):
    url = "https://api.openweathermap.org/data/2.5/forecast"
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    return r.json()

def plot_temps(forecast_json):
    
    times = []
    temps = []
    for entry in forecast_json["list"]:
        dt = datetime.datetime.fromtimestamp(entry["dt"])
        times.append(dt)
        temps.append(entry["main"]["temp"])
    plt.figure(figsize=(10,4))
    plt.plot(times, temps, marker="o")
    plt.xlabel("Time")
    plt.ylabel("Temperature (°C)")
    plt.title(f"Temperature forecast for {forecast_json['city']['name']}")
    plt.tight_layout()
    plt.xticks(rotation=45)
    plt.show()

if __name__ == "__main__":
    city = input("Enter city name (default: Manila): ").strip() or "Manila"
    print(f"Fetching forecast for {city} ...")
    data = fetch_forecast(city)
    print(f"City: {data['city']['name']} — {len(data['list'])} forecast points")
    plot_temps(data)
