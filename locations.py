import requests
from auth import get_access_token


def get_locations():

    token = get_access_token()

    url = "https://ws-api.toasttab.com/restaurants/v1/restaurants"

    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json",
        "Content-Type": "application/json"
    }

    response = requests.post(
        url,
        headers=headers,
        json={}
    )

    print("Status:", response.status_code)
    print(response.text[:1000])


get_locations()