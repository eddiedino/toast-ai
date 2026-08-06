from database_regional_report import get_database_regional_report
from recommendations import generate_regional_recommendations
from store_health import calculate_store_health
from priority_actions import generate_priority_actions



def get_manager_dashboard(business_date):

    report = get_database_regional_report(
        business_date
    )


    stores = report.get(
        "stores",
        []
    )


    # =========================
    # REMOVE DUPLICATE STORES
    # =========================

    store_map = {}

    for store in stores:

        store_name = store.get(
            "store"
        )

        store_map[store_name] = store


    stores = list(
        store_map.values()
    )



    # =========================
    # Rankings
    # =========================

    top_stores = sorted(
        stores,
        key=lambda x: x.get("revenue", 0),
        reverse=True
    )[:3]


    bottom_stores = sorted(
        stores,
        key=lambda x: x.get("revenue", 0)
    )[:3]


    best_efficiency = sorted(
        stores,
        key=lambda x: x.get(
            "revenue_per_labor_hour",
            0
        ),
        reverse=True
    )[:3]



    # =========================
    # Alerts
    # =========================

    alerts = []


    for store in stores:

        overtime = store.get(
            "overtime_hours",
            0
        )

        average_ticket = store.get(
            "average_ticket",
            0
        )

        efficiency = store.get(
            "revenue_per_labor_hour",
            0
        )


        if overtime >= 8:

            alerts.append({

                "store": store["store"],

                "issue": "High overtime",

                "details": f"{overtime:.2f} OT hours"

            })


        if average_ticket < 25:

            alerts.append({

                "store": store["store"],

                "issue": "Low average ticket",

                "details": f"${average_ticket:.2f} average ticket"

            })


        if efficiency < 60:

            alerts.append({

                "store": store["store"],

                "issue": "Low labor efficiency",

                "details": (
                    f"${efficiency:.2f} revenue per labor hour"
                )

            })



    recommendations = generate_regional_recommendations(
        stores
    )


    store_health = calculate_store_health(
        stores
    )


    priority_actions = generate_priority_actions(
        store_health,
        alerts,
        recommendations
    )



    total_orders = sum(

        store.get(
            "orders",
            0
        )

        for store in stores

    )


    weighted_ticket = sum(

        store.get(
            "average_ticket",
            0
        )
        *
        store.get(
            "orders",
            0
        )

        for store in stores

    )


    regional_average_ticket = (

        weighted_ticket / total_orders

        if total_orders > 0

        else 0

    )



    return {

        "business_date": business_date,


        "summary": {

            "stores": len(stores),

            "revenue": round(

                sum(

                    store.get(
                        "revenue",
                        0
                    )

                    for store in stores

                ),

                2

            ),


            "labor_hours": round(

                sum(

                    store.get(
                        "labor_hours",
                        0
                    )

                    for store in stores

                ),

                2

            ),


            "overtime_hours": round(

                sum(

                    store.get(
                        "overtime_hours",
                        0
                    )

                    for store in stores

                ),

                2

            ),


            "average_ticket": round(

                regional_average_ticket,

                2

            )

        },


        # KEEP TOP 3 FOR REGIONAL VIEW
        "top_stores": top_stores,


        # NEW - FULL LIST FOR MANAGER FILTERING
        "all_stores": stores,


        "bottom_stores": bottom_stores,


        "best_efficiency": best_efficiency,


        "store_health": store_health,


        "alerts": alerts,


        "recommendations": recommendations,


        "priority_actions": priority_actions

    }