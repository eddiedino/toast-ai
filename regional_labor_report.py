from restaurants import RESTAURANTS
from labor import get_labor_report
from concurrent.futures import ThreadPoolExecutor, as_completed


def analyze_labor(store_id, restaurant, business_date):

    print("Starting labor:", restaurant["name"])

    try:

        labor = get_labor_report(
            business_date,
            restaurant["guid"]
        )


        total_hours = sum(
            (employee.get("regular_hours") or 0) +
            (employee.get("overtime_hours") or 0)
            for employee in labor
        )


        overtime_hours = sum(
            employee.get("overtime_hours") or 0
            for employee in labor
        )


        return {

            "store": restaurant["name"],

            "employees_worked": len(labor),

            "labor_hours": round(
                total_hours,
                2
            ),

            "overtime_hours": round(
                overtime_hours,
                2
            )

        }


    except Exception as e:

        return {

            "store": restaurant["name"],

            "error": str(e)

        }



def get_regional_labor_report(business_date):

    stores = []


    with ThreadPoolExecutor(
        max_workers=5
    ) as executor:


        futures = {

            executor.submit(
                analyze_labor,
                store_id,
                restaurant,
                business_date
            ): restaurant["name"]

            for store_id, restaurant in RESTAURANTS.items()

        }


        for future in as_completed(futures):

            stores.append(
                future.result()
            )


    stores.sort(
        key=lambda x: x.get("labor_hours", 0)
    )


    return {

        "business_date": business_date,

        "stores_analyzed": len(stores),

        "labor_rankings": stores

    }