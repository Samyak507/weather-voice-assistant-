import requests
import config

def extract_city(text: str):
    if not text:
        return None
    words = text.split()
    # Very simple city extraction
    return words[-1]

def get_weather(city: str):
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={config.WEATHER_API_KEY}&units=metric"
        res = requests.get(url).json()

        if res.get("cod") != 200:
            return None, "City not found"

        return {
            "temp": res["main"]["temp"],
            "desc": res["weather"][0]["description"]
        }, None

    except Exception as e:
        return None, str(e)
