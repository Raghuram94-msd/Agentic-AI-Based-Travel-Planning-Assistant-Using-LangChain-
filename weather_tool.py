import requests
from langchain.tools import tool

CITY_COORDS = {
    "Delhi": (28.61, 77.23),
    "Mumbai": (19.07, 72.88),
    "Goa": (15.2993, 74.1240),
    "Bangalore": (12.97, 77.59),
    "Chennai": (13.08, 80.27),
    "Hyderabad": (17.38, 78.48),
    "Kolkata": (22.57, 88.36),
    "Jaipur": (26.91, 75.79),
}

@tool
def get_weather(city: str) -> dict:
    """
    Get 7-day daily maximum temperature forecast for a city using Open-Meteo.
    """
    if city not in CITY_COORDS:
        return {"error": "City not supported"}

    lat, lon = CITY_COORDS[city]

    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}"
        f"&longitude={lon}"
        "&daily=temperature_2m_max"
        "&timezone=auto"
    )

    data = requests.get(url, timeout=10).json()

    return {
        "city": city,
        "daily_max_temperature": data["daily"]["temperature_2m_max"]
    }

