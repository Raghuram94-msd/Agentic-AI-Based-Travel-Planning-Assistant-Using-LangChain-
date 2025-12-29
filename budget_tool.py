#!/usr/bin/env python
# coding: utf-8

# In[ ]:


from langchain.tools import tool

@tool
def estimate_budget(
    flight_price: int,
    hotel_price_per_night: int,
    days: int,
    daily_local_expense: int = 1500
) -> dict:
    """
    Estimate total trip budget by summing flight, hotel, and daily local expenses.
    """

    hotel_cost = hotel_price_per_night * days
    local_cost = daily_local_expense * days

    total_cost = flight_price + hotel_cost + local_cost

    return {
        "flight_cost": flight_price,
        "hotel_cost": hotel_cost,
        "local_expenses": local_cost,
        "total_budget": total_cost,
        "assumptions": {
            "daily_local_expense": daily_local_expense
        }
    }

