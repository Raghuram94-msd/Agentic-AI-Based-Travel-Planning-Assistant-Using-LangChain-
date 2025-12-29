import json
from langchain.tools import tool

with open("data/places.json") as f:
    places = json.load(f)

@tool
def find_top_places(city: str, limit: int = 3) -> dict:
    """
    Find top-rated tourist places in a given city.
    """
    city_places = [p for p in places if p["city"].lower() == city.lower()]
    top = sorted(city_places, key=lambda x: -x["rating"])[:limit]
    return {"places": top}
