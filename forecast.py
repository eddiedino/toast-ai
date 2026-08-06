from sales import get_sales_report
from datetime import datetime, timedelta


def get_forecast(business_date):

    current_date = datetime.strptime(
        business_date,
        "%Y-%m-%d"
    )

    # Previous week same day
    previous_week = (
        current_date - timedelta(days=7)
    ).strftime("%Y-%m-%d")

    # Get historical data
    current_sales = get_sales_report(business_date)
    previous_sales = get_sales_report(previous_week)


    # Average revenue
    avg_revenue = (
        current_sales["total_revenue"] +
        previous_sales["total_revenue"]
    ) / 2


    # Average orders
    avg_orders = (
        current_sales["orders"] +
        previous_sales["orders"]
    ) / 2


    # Trend calculation
    revenue_change = (
        current_sales["total_revenue"] -
        previous_sales["total_revenue"]
    )


    if revenue_change > 0:
        trend = "increasing"
        forecast_revenue = avg_revenue * 1.05

    else:
        trend = "decreasing"
        forecast_revenue = avg_revenue * 0.95


    return {

        "forecast_date": business_date,

        "expected_revenue": round(
            forecast_revenue,
            2
        ),

        "expected_orders": round(
            avg_orders
        ),

        "trend": trend,

        "based_on": [
            business_date,
            previous_week
        ]
    }