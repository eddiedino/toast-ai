from sales import get_sales_report
from labor import get_labor_report
from menu_analysis import get_menu_analysis
from hourly_sales import get_hourly_sales
from recommendations import generate_recommendations
from alerts import generate_alerts
from health_score import calculate_health_score
from opportunities import generate_opportunities


def calculate_daily_score(sales, labor):
    score = 100
    notes = []

    # Revenue
    if sales["total_revenue"] >= 5000:
        notes.append("Strong sales day.")
    else:
        score -= 3
        notes.append("Revenue below $5,000.")

    # Average ticket
    if sales["average_ticket"] >= 25:
        notes.append("Average ticket met target.")
    else:
        score -= 5
        notes.append("Average ticket below $25.")

    # Overtime
    if labor["overtime_hours"] > 2:
        score -= 5
        notes.append("High overtime.")
    else:
        notes.append("Overtime remained low.")

    # Grade
    if score >= 95:
        grade = "A+"
    elif score >= 90:
        grade = "A"
    elif score >= 85:
        grade = "A-"
    elif score >= 80:
        grade = "B+"
    elif score >= 75:
        grade = "B"
    elif score >= 70:
        grade = "C"
    else:
        grade = "Needs Attention"

    return {
        "score": score,
        "grade": grade,
        "notes": notes
    }


def get_manager_briefing(business_date):

    # Pull all restaurant data
    sales = get_sales_report(business_date)
    labor = get_labor_report(business_date)
    menu = get_menu_analysis(business_date)
    hourly = get_hourly_sales(business_date)


    # Labor calculations
    total_hours = sum(
        (employee.get("regular_hours") or 0) +
        (employee.get("overtime_hours") or 0)
        for employee in labor
    )

    overtime_hours = sum(
        employee.get("overtime_hours") or 0
        for employee in labor
    )


    labor_summary = {
        "employees_worked": len(labor),
        "total_hours": round(total_hours, 2),
        "overtime_hours": round(overtime_hours, 2)
    }


    # Insights
    insights = []

    if len(labor) > 0:
        orders_per_employee = sales["orders"] / len(labor)

        insights.append(
            f"Each employee handled about {orders_per_employee:.1f} orders."
        )


    if sales["average_ticket"] >= 25:
        insights.append(
            "Average ticket was strong."
        )
    else:
        insights.append(
            "Average ticket has room for improvement."
        )


    if overtime_hours > 2:
        insights.append(
            f"{overtime_hours:.2f} overtime hours were worked."
        )
    else:
        insights.append(
            "Overtime remained low."
        )


    # Daily score
    daily_score = calculate_daily_score(
        sales,
        labor_summary
    )


    # Recommendations
    recommendations = generate_recommendations(
        sales,
        labor_summary,
        menu,
        hourly
    )


    # Alerts
    alerts = generate_alerts(
        sales,
        labor_summary,
        menu,
        hourly
    )

    # Opportunities
    opportunities = generate_opportunities(
        sales,
        labor_summary,
        menu,
        hourly
    )

    # Health score
    health_score = calculate_health_score(
        sales,
        labor_summary,
        menu,
        hourly
    )


    return {
        "business_date": business_date,

        "daily_score": daily_score,

        "health_score": health_score,

        "sales": sales,

        "labor": labor_summary,

        "menu_analysis": menu,

        "hourly_sales": hourly,

        "insights": insights,

        "alerts": alerts,

        "opportunities": opportunities,

        "recommendations": recommendations
    }