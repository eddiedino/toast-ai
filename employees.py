import os
import requests
from dotenv import load_dotenv
from auth import get_access_token

load_dotenv()

BASE_URL = "https://ws-api.toasttab.com/labor/v1/employees"


def get_employees():
    token = get_access_token()

    headers = {
        "Authorization": f"Bearer {token}",
        "Toast-Restaurant-External-ID": os.getenv("TOAST_RESTAURANT_GUID"),
        "Accept": "application/json"
    }

    response = requests.get(BASE_URL, headers=headers)
    response.raise_for_status()

    data = response.json()

    employees = {}

    for employee in data:
        employees[employee["guid"]] = (
            f'{employee["firstName"]} {employee["lastName"]}'
        )

    return employees