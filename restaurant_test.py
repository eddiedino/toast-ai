import requests
from auth import get_access_token

token = get_access_token()

headers = {
    "Authorization": f"Bearer {token}"
}

response = requests.get(
    "https://ws-api.toasttab.com/config/v2/restaurants",
    headers=headers
)

print(response.status_code)
print(response.text)