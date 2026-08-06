from sales import get_sales_report
from labor import get_labor_report
from insights import generate_insights


def get_daily_summary(business_date):
    # Get Sales & Labor Data
    sales = get_sales_report(business_date)
    labor = get_labor_report(business_date)

    # Calculate Total Labor Cost
    labor_cost = sum(
        (employee.get("hourly_wage") or 0)
        * (
            (employee.get("regular_hours") or 0)
            + (employee.get("overtime_hours") or 0)
        )
        for employee in labor
    )

    # Calculate Labor Percentage
    labor_percent = (
        (labor_cost / sales["total_sales"]) * 100
        if sales["total_sales"] > 0
        else 0
    )

    # Generate AI Insights
    insights = generate_insights(
        {
            "labor_percent": labor_percent,
            "average_ticket": sales["average_ticket"],
            "busiest_hour": sales["busiest_hour"],
            "cash_sales": sales["cash_sales"],
            "card_sales": sales["card_sales"],
        }
    )

    return {
        "date": business_date,
        "sales": sales["total_sales"],
        "orders": sales["orders"],
        "average_ticket": sales["average_ticket"],
        "cash_sales": sales["cash_sales"],
        "card_sales": sales["card_sales"],
        "busiest_hour": sales["busiest_hour"],
        "labor_cost": round(labor_cost, 2),
        "labor_percent": round(labor_percent, 2),
        "top_items": sales["top_items"][:5],
        "hourly_sales": sales["hourly_sales"],
        "insights": insights,
    }