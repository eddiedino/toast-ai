from restaurants import RESTAURANTS
from sales import get_sales_report
from concurrent.futures import ThreadPoolExecutor, as_completed
import time


def analyze_store(store_id, restaurant, business_date):

    start = time.time()

    try:

        print("Starting:", restaurant["name"])

        sales = get_sales_report(
            business_date,
            restaurant["guid"]
        )

        print("Finished:", restaurant["name"])


        return {
            "store": restaurant["name"],
            "revenue": sales["total_revenue"],
            "orders": sales["orders"],
            "average_ticket": sales["average_ticket"],
            "response_time": round(time.time() - start, 2)
        }


    except Exception as e:

        return {
            "store": restaurant["name"],
            "error": str(e)
        }



def get_regional_report(business_date):

    stores = []


    with ThreadPoolExecutor(max_workers=5) as executor:

        futures = [
            executor.submit(
                analyze_store,
                store_id,
                restaurant,
                business_date
            )
            for store_id, restaurant in RESTAURANTS.items()
        ]


        for future in as_completed(futures):
            stores.append(
                future.result()
            )


    stores.sort(
        key=lambda x: x.get("revenue", 0),
        reverse=True
    )


    return {
        "business_date": business_date,
        "stores_analyzed": len(stores),
        "total_regional_revenue": round(
            sum(x.get("revenue", 0) for x in stores),
            2
        ),
        "rankings": stores
    }