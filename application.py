from flask import Flask, render_template, jsonify, request
import requests

application = Flask(__name__)

def get_coordinates(city_name):
    """ Converts city name to Lat/Lon using Open-Meteo Geocoding """
    try:
        url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json"
        response = requests.get(url)
        data = response.json()
        if "results" in data:
            return data["results"][0]
        return None
    except Exception as e:
        print(f"Geocoding error: {e}")
        return None

@application.route('/')
def dashboard():
    return render_template('dashboard.html')

@application.route('/api/geocode')
def geocode():
    city = request.args.get('city')
    if not city:
        return jsonify({"error": "No city provided"}), 400
    
    result = get_coordinates(city)
    if result:
        return jsonify({
            "name": result["name"],
            "lat": result["latitude"],
            "lon": result["longitude"],
            "country": result.get("country", "Unknown")
        })
    return jsonify({"error": "City not found"}), 404

@application.route('/api/weather')
def get_weather():
    # Get lat/lon from URL params, default to Ahmedabad if missing
    lat = request.args.get('lat', "23.0225")
    lon = request.args.get('lon', "72.5714")
    
    try:
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m&hourly=temperature_2m&forecast_days=1"
        response = requests.get(url)
        return jsonify(response.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    application.run(port=8080)