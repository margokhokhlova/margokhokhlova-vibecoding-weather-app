import random
import requests
from flask import Flask, render_template, jsonify

app = Flask(__name__)

# Coordinates for Paris, France
PARIS_LAT = 48.8566
PARIS_LON = 2.3522

FALLBACK_ADVICE = [
    {"q": "Simplicity is the ultimate sophistication.", "a": "Leonardo da Vinci"},
    {"q": "The only true wisdom is in knowing you know nothing.", "a": "Socrates"},
    {"q": "Well begun is half done.", "a": "Aristotle"},
    {"q": "A cat has absolute emotional honesty: human beings may hide their feelings, but a cat does not.", "a": "Ernest Hemingway"},
    {"q": "In the middle of difficulty lies opportunity.", "a": "Albert Einstein"},
    {"q": "The mind is not a vessel to be filled, but a fire to be kindled.", "a": "Plutarch"},
    {"q": "Time spent with cats is never wasted.", "a": "Sigmund Freud"},
    {"q": "An unexamined life is not worth living.", "a": "Socrates"},
    {"q": "The secret of getting ahead is getting started.", "a": "Mark Twain"},
    {"q": "Happiness is not something ready made. It comes from your own actions.", "a": "Dalai Lama"}
]

def get_weather_info(code, is_day):
    """
    Map WMO weather code to the corresponding custom image, human-readable description, and icon.
    WMO Weather Interpretation Codes (https://open-meteo.com/en/docs)
    """
    if code == 0:
        if is_day:
            return {"image": "sunny.jpg", "description": "Clear Sky", "icon": "☀️"}
        else:
            return {"image": "night.jpg", "description": "Clear Night", "icon": "🌙"}
    elif code in [1, 2, 3]:
        desc = {1: "Mainly Clear", 2: "Partly Cloudy", 3: "Overcast"}[code]
        if is_day:
            image = "sunny.jpg" if code == 1 else "cloudy.jpg"
            return {"image": image, "description": desc, "icon": "⛅" if code < 3 else "☁️"}
        else:
            return {"image": "night.jpg", "description": desc, "icon": "🌙"}
    elif code in [45, 48]:
        return {"image": "cloudy.jpg", "description": "Foggy", "icon": "🌫️"}
    elif code in [51, 53, 55, 56, 57, 61, 63, 65, 66, 67, 80, 81, 82, 95, 96, 99]:
        desc = "Rainy"
        icon = "🌧️"
        if code in [51, 53, 55]: 
            desc = "Drizzle"
            icon = "🌦️"
        elif code in [95, 96, 99]: 
            desc = "Thunderstorm"
            icon = "⛈️"
        return {"image": "rainy.jpg", "description": desc, "icon": icon}
    elif code in [71, 73, 75, 77, 85, 86]:
        return {"image": "snowy.jpg", "description": "Snowy", "icon": "❄️"}
    else:
        if is_day:
            return {"image": "sunny.jpg", "description": "Unspecified Weather", "icon": "🌤️"}
        else:
            return {"image": "night.jpg", "description": "Unspecified Weather", "icon": "🌙"}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/weather")
def weather():
    try:
        url = (
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={PARIS_LAT}&longitude={PARIS_LON}"
            f"&current=temperature_2m,relative_humidity_2m,apparent_temperature,is_day,weather_code,wind_speed_10m"
            f"&timezone=Europe/Paris"
        )
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        current = data.get("current", {})
        temp = current.get("temperature_2m")
        humidity = current.get("relative_humidity_2m")
        feels_like = current.get("apparent_temperature")
        is_day = current.get("is_day", 1)
        weather_code = current.get("weather_code", 0)
        wind_speed = current.get("wind_speed_10m")
        
        info = get_weather_info(weather_code, is_day)
        
        weather_data = {
            "city": "Paris",
            "temperature": temp,
            "humidity": humidity,
            "feels_like": feels_like,
            "wind_speed": wind_speed,
            "description": info["description"],
            "icon": info["icon"],
            "image": f"/static/images/{info['image']}",
            "is_day": is_day
        }
        return jsonify(weather_data)
    except Exception as e:
        return jsonify({"error": "Failed to fetch weather data", "details": str(e)}), 500

@app.route("/api/advice")
def advice():
    try:
        response = requests.get("https://zenquotes.io/api/random", timeout=5)
        response.raise_for_status()
        data = response.json()
        if isinstance(data, list) and len(data) > 0:
            quote = data[0].get("q")
            author = data[0].get("a")
            return jsonify({"advice": quote, "author": author})
    except Exception as e:
        app.logger.warning(f"Failed to fetch from ZenQuotes API: {e}. Using fallback.")
    
    selected = random.choice(FALLBACK_ADVICE)
    return jsonify({"advice": selected["q"], "author": selected["a"]})

if __name__ == "__main__":
    app.run(debug=True, port=5001)

