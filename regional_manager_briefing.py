from regional_report import get_regional_report


def get_regional_manager_briefing(business_date):

    print("Manager briefing called")

    sales = get_regional_report(
        business_date
    )


    stores = sales["rankings"]


    alerts = []


    for store in stores:

        if store.get("average_ticket", 0) < 25:
            alerts.append(
                f"{store['store']} has low average ticket: ${store['average_ticket']}"
            )


    return {

        "business_date": business_date,

        "summary": {
            "total_revenue": sales["total_regional_revenue"],
            "stores": sales["stores_analyzed"]
        },

        "top_stores": stores[:3],

        "bottom_stores": stores[-3:],

        "alerts": alerts

    }