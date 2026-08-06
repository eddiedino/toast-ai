import os
import requests
from auth import get_access_token


def create_report(start_date, end_date):
    token = get_access_token()

    api_url = os.getenv("TOAST_API_URL").rstrip("/")
    restaurant_id = os.getenv("TOAST_RESTAURANT_GUID")

    url = f"{api_url}/era/v1/metrics"

    payload = {
        "startBusinessDate": start_date,
        "endBusinessDate": end_date,
        "restaurantIds": [restaurant_id],
        "excludedRestaurantIds": [],
        "groupBy": []
    }

    headers = {
        "Authorization": f"Bearer {token}",
        "Toast-Restaurant-External-ID": restaurant_id,
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

    response = requests.post(url, json=payload, headers=headers)

    response.raise_for_status()

    return response.json()


def get_report(report_guid):
    token = get_access_token()

    api_url = os.getenv("TOAST_API_URL").rstrip("/")
    restaurant_id = os.getenv("TOAST_RESTAURANT_GUID")

    url = f"{api_url}/era/v1/metrics/{report_guid}"

    headers = {
        "Authorization": f"Bearer {token}",
        "Toast-Restaurant-External-ID": restaurant_id,
        "Accept": "application/json"
    }

    response = requests.get(url, headers=headers)

    response.raise_for_status()

    return response.json()