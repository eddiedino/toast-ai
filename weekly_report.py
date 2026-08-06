from sales import get_sales_report
from labor import get_labor_report
from datetime import datetime, timedelta


def get_weekly_report(end_date):

    end = datetime.strptime(
        end_date,
        "%Y-%m-%d"
    )

    days = []

    total_revenue = 0
    total_orders = 0
    total_hours = 0
    total_overtime = 0

    best_day = None
    worst_day = None

    best_sales = 0
    worst_sales = None


    # Last 7 days
    for i in range(7):

        day = (
            end - timedelta(days=i)
        ).strftime("%Y-%m-%d")

        days.append(day)

        sales = get_sales_report(day)
        labor = get_labor_report(day)


        revenue = sales["total_revenue"]

        total_revenue += revenue
        total_orders += sales["orders"]


        hours = sum(
            (employee.get("regular_hours") or 0) +
            (employee.get("overtime_hours") or 0)
            for employee in labor
        )

        overtime = sum(
            employee.get("overtime_hours") or 0
            for employee in labor
        )


        total_hours += hours
        total_overtime += overtime


        # Best day
        if revenue > best_sales:
            best_sales = revenue
            best_day = day


        # Worst day
        if worst_sales is None or revenue < worst_sales:
            worst_sales = revenue
            worst_day = day



    average_daily_sales = (
        total_revenue / 7
    )


    insights = []


    if best_day:
        insights.append(
            f"Best sales day was {best_day} with ${best_sales:,.2f} revenue."
        )


    if worst_day:
        insights.append(
            f"Lowest sales day was {worst_day} with ${worst_sales:,.2f} revenue."
        )


    if total_overtime < 10:
        insights.append(
            "Labor overtime stayed controlled."
        )
    else:
        insights.append(
            "Overtime should be reviewed."
        )


    return {

        "week_ending": end_date,

        "days_analyzed": days,

        "sales": {
            "total_revenue": round(total_revenue, 2),
            "total_orders": total_orders,
            "average_daily_sales": round(
                average_daily_sales,
                2
            )
        },

        "labor": {
            "total_hours": round(total_hours, 2),
            "overtime_hours": round(total_overtime, 2)
        },

        "best_day": best_day,

        "worst_day": worst_day,

        "insights": insights
    }