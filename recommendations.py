def generate_recommendations(
    sales,
    labor,
    menu,
    hourly
):

    recommendations = []


    # Average ticket

    if sales.get("average_ticket", 0) < 25:

        recommendations.append(
            "Average ticket is below target. Consider promoting combos, drinks, or add-ons."
        )


    # Labor

    if labor.get("overtime_hours", 0) > 2:

        recommendations.append(
            "Overtime is elevated. Review scheduling and shift coverage."
        )

    else:

        recommendations.append(
            "Labor efficiency looks good with controlled overtime."
        )


    # Top item

    top_items = menu.get(
        "top_items",
        []
    )


    if top_items:

        top_item = top_items[0]

        recommendations.append(
            f"{top_item[0]} is your strongest seller with {top_item[1]} sold. Ensure prep levels support demand."
        )


    # Busiest hour

    busiest = hourly.get(
        "busiest_hour"
    )


    if busiest:

        recommendations.append(
            f"Peak sales hour was {busiest}:00. Make sure staffing is strongest during this period."
        )


    return recommendations




# REGIONAL MANAGER RECOMMENDATIONS

def generate_regional_recommendations(stores):

    recommendations = []


    for store in stores:

        name = store.get(
            "store",
            "Unknown Store"
        )


        overtime = store.get(
            "overtime_hours",
            0
        )


        ticket = store.get(
            "average_ticket",
            0
        )


        efficiency = store.get(
            "revenue_per_labor_hour",
            0
        )


        # Overtime Alert

        if overtime >= 8:

            recommendations.append({

                "store": name,

                "priority": "HIGH",

                "issue": "High overtime",

                "recommendation":
                    f"Review scheduling and shift overlap. "
                    f"{name} has {overtime} OT hours."

            })


        # Ticket Alert

        if ticket < 25:

            recommendations.append({

                "store": name,

                "priority": "MEDIUM",

                "issue": "Low average ticket",

                "recommendation":
                    f"Increase add-ons, drinks, and combos. "
                    f"Current average ticket is ${ticket}."

            })


        # Labor Efficiency Alert

        if efficiency < 60:

            recommendations.append({

                "store": name,

                "priority": "HIGH",

                "issue": "Low labor efficiency",

                "recommendation":
                    f"Review labor deployment. "
                    f"Revenue per labor hour is ${efficiency}."

            })


    return recommendations