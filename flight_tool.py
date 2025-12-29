import json
from langchain.tools import tool

with open("data/flights.json") as f:
    flights = json.load(f)

@tool
def search_flights(source: str, destination: str) -> dict:
    """
    Search for the cheapest available flight between two cities.
    """
    matches = [
        f for f in flights
        if f["from"].lower() == source.lower()
        and f["to"].lower() == destination.lower()
    ]
    if not matches:
        return {"error": "No flights found"}
    best = min(matches, key=lambda x: x["price"])
    return {"flight": best, "reason": "Cheapest flight"}
