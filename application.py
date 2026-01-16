from flask import Flask, render_template, jsonify
import requests

application = Flask(__name__)

# Coordinates for Ahmedabad, India
# (You can change these to any city: London is 51.50, -0.12)
LAT = "23.0225"
LON = "72.5714"

def fetch_weather():
    """ Fetches weather data from Open-Meteo (No API Key needed) """
    try:
        url = f"https://api.open-meteo.com/v1/forecast?latitude={LAT}&longitude={LON}&current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m&hourly=temperature_2m,precipitation_probability&timezone=auto&forecast_days=1"
        
        response = requests.get(url)
        data = response.json()
        
        return data
    except Exception as e:
        print(f"Error fetching weather: {e}")
        return None

@application.route('/')
def dashboard():
    return render_template('dashboard.html')

@application.route('/api/weather')
def get_weather():
    data = fetch_weather()
    if data:
        return jsonify(data)
    return jsonify({"error": "Failed to fetch data"}), 500

if __name__ == '__main__':
    application.run(port=8080)