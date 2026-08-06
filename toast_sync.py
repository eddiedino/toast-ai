from sales import get_sales_report
from labor import get_labor_report
from database import (
    save_sales,
    save_labor,
    create_tables
)


def sync_store_date(
    business_date,
    restaurant_guid,
    store_name
):

    print("========== TOAST SYNC ==========")
    print("DATE:", business_date)
    print("STORE:", store_name)


    create_tables()


    # SALES

    sales = get_sales_report(
        business_date,
        restaurant_guid
    )


    save_sales(
        business_date,
        store_name,
        sales
    )


    print(
        "Saved sales:",
        sales.get("total_revenue", 0)
    )


    # LABOR

    labor = get_labor_report(
        business_date,
        restaurant_guid
    )


    save_labor(
        business_date,
        store_name,
        labor
    )


    print("Saved labor")


    return {
        "status": "success",
        "date": business_date,
        "store": store_name
    }