from database_reports import (
    get_sales_from_database,
    get_labor_from_database
)


def get_database_regional_report(business_date):

    sales_raw = get_sales_from_database(
        business_date
    )

    labor_raw = get_labor_from_database(
        business_date
    )


    # Remove duplicate stores

    sales_map = {}

    for store in sales_raw:
        sales_map[store["store"]] = store

    sales = list(
        sales_map.values()
    )


    labor_map = {}

    for store in labor_raw:
        labor_map[store["store"]] = store


    stores = []


    for store in sales:

        labor_data = labor_map.get(
            store["store"],
            {}
        )


        hours = labor_data.get(
            "labor_hours",
            0
        )


        revenue = store.get(
            "revenue",
            0
        )


        stores.append({

            "store": store["store"],

            "revenue": revenue,

            "orders": store.get(
                "orders",
                0
            ),

            "average_ticket": store.get(
                "average_ticket",
                0
            ),

            "labor_hours": hours,

            "overtime_hours": labor_data.get(
                "overtime_hours",
                0
            ),

            "revenue_per_labor_hour": round(
                revenue / hours,
                2
            ) if hours else 0

        })


    stores.sort(
        key=lambda x: x["revenue"],
        reverse=True
    )


    total_labor_hours = sum(
        x["labor_hours"]
        for x in stores
    )


    total_overtime_hours = sum(
        x["overtime_hours"]
        for x in stores
    )


    total_orders = sum(
        x["orders"]
        for x in stores
    )


    regional_average_ticket = (
        sum(
            x["average_ticket"] * x["orders"]
            for x in stores
        )
        / total_orders
        if total_orders > 0
        else 0
    )


    return {

        "business_date": business_date,

        "stores_analyzed": len(stores),

        "total_revenue": round(
            sum(
                x["revenue"]
                for x in stores
            ),
            2
        ),

        "total_labor_hours": round(
            total_labor_hours,
            2
        ),

        "total_overtime_hours": round(
            total_overtime_hours,
            2
        ),

        "regional_average_ticket": round(
            regional_average_ticket,
            2
        ),

        "stores": stores

    }