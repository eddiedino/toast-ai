def generate_regional_insights(stores):

    insights = []

    if not stores:
        return ["No store data available."]


    # Best store
    best_store = max(
        stores,
        key=lambda x: x["revenue"]
    )

    insights.append(
        f"Top performing store is {best_store['store']} "
        f"with ${best_store['revenue']:.2f} revenue."
    )


    # Lowest store
    lowest_store = min(
        stores,
        key=lambda x: x["revenue"]
    )

    insights.append(
        f"Lowest performing store is {lowest_store['store']} "
        f"with ${lowest_store['revenue']:.2f} revenue. Review opportunities."
    )


    # Labor efficiency
    for store in stores:

        if store["orders"] > 0:

            orders_per_hour = (
                store["orders"] /
                store["labor_hours"]
            )

            if orders_per_hour < 2.5:

                insights.append(
                    f"{store['store']} has lower labor efficiency "
                    f"({orders_per_hour:.1f} orders/hour)."
                )


    return insights