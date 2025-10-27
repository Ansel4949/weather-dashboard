from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weather(city):
    
    weather_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    weather_res = requests.get(weather_url).json()

    
    forecast_url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"
    forecast_res = requests.get(forecast_url).json()

    return weather_res, forecast_res

@app.route("/", methods=["GET", "POST"])
def index():
    weather_data = None
    forecast_data = None
    if request.method == "POST":
        city = request.form.get("city")
        weather_data, forecast_data = get_weather(city)
    return render_template("index.html", weather=weather_data, forecast=forecast_data)

if __name__ == "__main__":
    app.run(debug=True)
