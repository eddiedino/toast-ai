from orders import get_orders


def get_hourly_sales(business_date):

    orders = get_orders(business_date)

    hourly = {}

    for order in orders:

        if order.get("voided"):
            continue

        for check in order.get("checks", []):

            amount = check.get("totalAmount", 0)

            paid_date = check.get("paidDate")

            if paid_date:
                hour = paid_date[11:13]

                if hour not in hourly:
                    hourly[hour] = {
                        "sales": 0,
                        "orders": 0
                    }

                hourly[hour]["sales"] += amount
                hourly[hour]["orders"] += 1


    busiest_hour = None

    if hourly:
        busiest_hour = max(
            hourly,
            key=lambda x: hourly[x]["sales"]
        )


    return {
        "business_date": business_date,
        "hourly_sales": hourly,
        "busiest_hour": busiest_hour
    }