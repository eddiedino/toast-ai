from database_regional_report import get_database_regional_report


def get_trend_analysis(date1, date2):

    first = get_database_regional_report(date1)
    second = get_database_regional_report(date2)


    # Prevent false reports when data is missing

    if first.get("stores_analyzed", 0) == 0:

        return {
            "error": f"No data found for {date1}. Run daily sync first."
        }


    if second.get("stores_analyzed", 0) == 0:

        return {
            "error": f"No data found for {date2}. Run daily sync first."
        }



    revenue_change = (
        second["total_revenue"]
        -
        first["total_revenue"]
    )


    labor_change = (
        second["total_labor_hours"]
        -
        first["total_labor_hours"]
    )


    overtime_change = (
        second["total_overtime_hours"]
        -
        first["total_overtime_hours"]
    )


    ticket_change = (
        second["regional_average_ticket"]
        -
        first["regional_average_ticket"]
    )


    revenue_percent = (
        (revenue_change / first["total_revenue"]) * 100
        if first["total_revenue"] > 0
        else 0
    )


    labor_percent = (
        (labor_change / first["total_labor_hours"]) * 100
        if first["total_labor_hours"] > 0
        else 0
    )


    overtime_percent = (
        (overtime_change / first["total_overtime_hours"]) * 100
        if first["total_overtime_hours"] > 0
        else 0
    )


    return {

        "comparison": f"{date1} vs {date2}",


        "stores": {

            "previous": first["stores_analyzed"],

            "current": second["stores_analyzed"]

        },


        "revenue": {

            "previous": first["total_revenue"],

            "current": second["total_revenue"],

            "change": round(revenue_change, 2),

            "percent_change": round(
                revenue_percent,
                2
            )

        },


        "labor_hours": {

            "previous": first["total_labor_hours"],

            "current": second["total_labor_hours"],

            "change": round(
                labor_change,
                2
            ),

            "percent_change": round(
                labor_percent,
                2
            )

        },


        "overtime": {

            "previous": first["total_overtime_hours"],

            "current": second["total_overtime_hours"],

            "change": round(
                overtime_change,
                2
            ),

            "percent_change": round(
                overtime_percent,
                2
            )

        },


        "average_ticket": {

            "previous": first["regional_average_ticket"],

            "current": second["regional_average_ticket"],

            "change": round(
                ticket_change,
                2
            )

        }

    }