#!/usr/bin/env python
# coding: utf-8

# In[ ]:


from tools.flight_tool import search_flights
from tools.hotel_tool import recommend_hotel
from tools.places_tool import find_top_places
from tools.weather_tool import get_weather
from tools.budget_tool import estimate_budget


def plan_trip(source, destination, days=3):
    flight = search_flights.invoke({
        "source": source,
        "destination": destination
    })

    hotel = recommend_hotel.invoke({
        "city": destination,
        "min_stars": 3
    })

    places = find_top_places.invoke({
        "city": destination,
        "limit": days
    })

    weather = get_weather.invoke({
        "city": destination
    })

    flight_price = flight.get("flight", {}).get("price", 0)
    hotel_price = hotel.get("hotel", {}).get("price_per_night", 0)

    budget = estimate_budget.invoke({
        "flight_price": flight_price,
        "hotel_price_per_night": hotel_price,
        "days": days,
        "daily_local_expense": 1500
    })

    return {
        "flight": flight,
        "hotel": hotel,
        "places": places,
        "weather": weather,
        "budget": budget
    }


# 🔴 THIS PART IS CRITICAL
if __name__ == "__main__":
    from pprint import pprint

    print("\n===== OFFLINE TRAVEL PLAN =====\n")

    itinerary = plan_trip(
        source="Hyderabad",
        destination="Goa",
        days=3
    )

    pprint(itinerary)

    print("\n===== END =====\n")



