def calculate_store_health(stores):

    health_scores = []


    max_revenue = max(
        store.get("revenue", 0)
        for store in stores
    )


    max_efficiency = max(
        store.get("revenue_per_labor_hour", 0)
        for store in stores
    )


    max_ticket = max(
        store.get("average_ticket", 0)
        for store in stores
    )


    for store in stores:

        revenue = store.get(
            "revenue",
            0
        )

        efficiency = store.get(
            "revenue_per_labor_hour",
            0
        )

        ticket = store.get(
            "average_ticket",
            0
        )

        overtime = store.get(
            "overtime_hours",
            0
        )


        # Performance scores

        revenue_score = (
            revenue / max_revenue * 100
            if max_revenue
            else 0
        )


        efficiency_score = (
            efficiency / max_efficiency * 100
            if max_efficiency
            else 0
        )


        ticket_score = (
            ticket / max_ticket * 100
            if max_ticket
            else 0
        )


        # Stronger OT penalty

        if overtime <= 3:
            overtime_score = 100

        elif overtime <= 8:
            overtime_score = 80

        elif overtime <= 15:
            overtime_score = 60

        else:
            overtime_score = 35



        # Final score

        final_score = (

            revenue_score * 0.25 +

            efficiency_score * 0.35 +

            ticket_score * 0.20 +

            overtime_score * 0.20

        )


        # Operational rating

        if final_score >= 85:

            rating = "Excellent"

        elif final_score >= 75:

            rating = "Good"

        else:

            rating = "Needs Attention"



        # Override if serious operational issue

        if overtime >= 15 or efficiency < 60:

            rating = "Needs Attention"



        health_scores.append({

            "store": store["store"],

            "health_score": round(
                final_score,
                1
            ),

            "rating": rating,

            "details": {

                "revenue": revenue,

                "efficiency": efficiency,

                "average_ticket": ticket,

                "overtime": overtime

            }

        })


    health_scores.sort(
        key=lambda x: x["health_score"],
        reverse=True
    )


    return health_scores