import os
import requests
from auth import get_access_token
from dotenv import load_dotenv

load_dotenv()


def get_restaurants():

    token = get_access_token()

    url = "https://ws-api.toasttab.com/restaurants/v1/restaurants"

    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json"
    }

    response = requests.get(
        url,
        headers=headers
    )

    response.raise_for_status()

    restaurants = response.json()

    for restaurant in restaurants:
        print(
            restaurant.get("restaurantName"),
            "->",
            restaurant.get("guid")
        )

    return restaurants