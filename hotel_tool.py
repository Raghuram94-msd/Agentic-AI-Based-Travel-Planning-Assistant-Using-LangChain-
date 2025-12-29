import json
from langchain.tools import tool

with open("data/hotels.json") as f:
    hotels = json.load(f)

@tool
def recommend_hotel(city: str, min_stars: int = 3) -> dict:
    """
    Recommend the best value hotel in a city based on rating and price.
    """
    options = [h for h in hotels if h["city"].lower() == city.lower()]
    best = sorted(options, key=lambda x: (-x["stars"], x["price_per_night"]))[0]
    return {"hotel": best, "reason": "Best value hotel"}
