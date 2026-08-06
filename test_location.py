from auth import get_access_token
import requests
import os
from dotenv import load_dotenv

load_dotenv()

token = get_access_token()

url = "https://ws-api.toasttab.com/orders/v2/ordersBulk"

headers = {
    "Authorization": f"Bearer {token}",
    "Toast-Restaurant-External-ID": "217749",
    "Accept": "application/json"
}

params = {
    "businessDate": "20260725",
    "page": 1,
    "pageSize": 1
}

response = requests.get(
    url,
    headers=headers,
    params=params
)

print(response.status_code)
print(response.text[:500])