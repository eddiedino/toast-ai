from restaurants import RESTAURANTS
from labor import get_labor_report

for store_id, restaurant in RESTAURANTS.items():

    print("\nTESTING:", restaurant["name"])

    labor = get_labor_report(
        "2026-07-25",
        restaurant["guid"]
    )

    print(
        "Labor entries:",
        len(labor)
    )