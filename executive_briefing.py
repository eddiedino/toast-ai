from manager_dashboard import get_manager_dashboard


def get_executive_briefing(business_date):

    dashboard = get_manager_dashboard(
        business_date
    )


    summary = dashboard["summary"]

    top_stores = dashboard["top_stores"]

    alerts = dashboard["alerts"]

    recommendations = dashboard["recommendations"]


    briefing = []


    briefing.append(
        f"Regional Manager Briefing - {business_date}"
    )


    briefing.append(
        "\nPERFORMANCE SUMMARY"
    )


    briefing.append(
        f"Total Revenue: ${summary['revenue']:,.2f}"
    )

    briefing.append(
        f"Stores Analyzed: {summary['stores']}"
    )

    briefing.append(
        f"Average Ticket: ${summary['average_ticket']:.2f}"
    )

    briefing.append(
        f"Labor Hours: {summary['labor_hours']}"
    )

    briefing.append(
        f"Overtime Hours: {summary['overtime_hours']}"
    )


    briefing.append(
        "\nTOP PERFORMERS"
    )


    for index, store in enumerate(
        top_stores,
        start=1
    ):

        briefing.append(
            f"{index}. {store['store']} - "
            f"${store['revenue']:,.2f} revenue "
            f"({store['orders']} orders)"
        )


    briefing.append(
        "\nKEY ALERTS"
    )


    if alerts:

        for alert in alerts:

            briefing.append(
                f"- {alert['store']}: "
                f"{alert['issue']} - "
                f"{alert['details']}"
            )

    else:

        briefing.append(
            "- No major alerts"
        )


    briefing.append(
        "\nRECOMMENDED ACTIONS"
    )


    if recommendations:

        for rec in recommendations:

            briefing.append(
                f"- {rec['priority']} | "
                f"{rec['store']}: "
                f"{rec['recommendation']}"
            )

    else:

        briefing.append(
            "- No recommendations"
        )


    return "\n".join(
        briefing
    )