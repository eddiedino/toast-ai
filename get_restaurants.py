import requests
from auth import get_access_token
import os
from dotenv import load_dotenv

load_dotenv()


def get_restaurants():

    token = get_access_token()

    url = "https://ws-api.toasttab.com/restaurants/v1/restaurants"

    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json",
        "Toast-Restaurant-External-ID": os.getenv("TOAST_RESTAURANT_GUID")
    }

    response = requests.get(
        url,
        headers=headers
    )

    print("Status:", response.status_code)
    print(response.text[:500])

    response.raise_for_status()

    return response.json()


get_restaurants()