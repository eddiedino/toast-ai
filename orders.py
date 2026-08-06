import os
import requests
from auth import get_access_token
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("TOAST_API_URL").rstrip("/")


def get_orders(business_date, restaurant_guid):

    print("========== GET ORDERS ==========")

    token = get_access_token()

    print("✅ Got access token")

    business_date = business_date.replace("-", "")

    url = f"{BASE_URL}/orders/v2/ordersBulk"

    print("URL:", url)
    print("Business Date:", business_date)
    print("Restaurant:", restaurant_guid)


    headers = {
        "Authorization": f"Bearer {token}",
        "Toast-Restaurant-External-ID": restaurant_guid,
        "Accept": "application/json"
    }


    all_orders = []

    page = 1


    while True:

        print(f"\nRequesting page {page}...")


        params = {
            "businessDate": business_date,
            "page": page,
            "pageSize": 100
        }


        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=120
        )


        print("Status Code:", response.status_code)


        # Show Toast error details
        if response.status_code != 200:
            print("========== TOAST ERROR ==========")
            print(response.text)
            print("=================================")


        response.raise_for_status()


        orders = response.json()


        print(
            f"Returned {len(orders)} orders"
        )


        if not orders:
            break


        all_orders.extend(orders)


        if len(orders) < 100:
            break


        page += 1


    print(
        f"\nTotal Orders Loaded: {len(all_orders)}"
    )


    return all_orders