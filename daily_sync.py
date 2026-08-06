from restaurants import RESTAURANTS
from sales import get_sales_report
from labor import get_labor_report
from database import (
    create_tables,
    save_sales,
    save_labor
)


def run_daily_sync(business_date):

    print("========== DAILY SYNC ==========")

    create_tables()


    for store_id, restaurant in RESTAURANTS.items():

        print(
            "\nSyncing:",
            restaurant["name"]
        )


        try:

            sales = get_sales_report(
                business_date,
                restaurant["guid"]
            )


            save_sales(
                business_date,
                restaurant["name"],
                sales
            )


            print("✅ Sales saved")


        except Exception as e:

            print(
                "Sales failed:",
                e
            )


        try:

            labor = get_labor_report(
                business_date,
                restaurant["guid"]
            )


            save_labor(
                business_date,
                restaurant["name"],
                labor
            )


            print("✅ Labor saved")


        except Exception as e:

            print(
                "Labor failed:",
                e
            )


    print("\n🔥 DAILY SYNC COMPLETE")