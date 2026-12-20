"""Step 2: Fetch current rainfall/temperature from Open-Meteo."""
import os
import requests
from dotenv import load_dotenv

load_dotenv()
OPEN_METEO_URL = os.getenv("OPEN_METEO_URL", "https://api.open-meteo.com/v1/forecast")

def fetch_weather(lat: float, lon: float) -> dict:
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,precipitation,rain",
    }
    try:
        resp = requests.get(OPEN_METEO_URL, params=params, timeout=10)
        resp.raise_for_status()
        current = resp.json().get("current", {})
        return {
            "temperature_c": current.get("temperature_2m"),
            "precipitation_mm": current.get("precipitation"),
            "rain_mm": current.get("rain"),
            "source": "open-meteo",
        }
    except requests.RequestException as exc:
        return {"error": str(exc), "source": "fallback"}

if __name__ == "__main__":
    print(fetch_weather(9.0579, 7.4951))
