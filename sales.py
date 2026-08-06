from collections import Counter
from orders import get_orders


def get_sales_report(business_date, restaurant_guid):

    orders = get_orders(
        business_date,
        restaurant_guid
    )

    total_revenue = 0.0
    total_tax = 0.0
    total_tips = 0.0

    menu_items = Counter()


    for order in orders:

        # Skip voided orders
        if order.get("voided"):
            continue

        for check in order.get("checks", []):

            total_revenue += check.get(
                "totalAmount",
                0.0
            )

            total_tax += check.get(
                "taxAmount",
                0.0
            )


            # Menu items
            for selection in check.get("selections", []):

                name = selection.get("displayName")


                if (
                    not name
                    or name == "--------------"
                    or name == "None"
                    or "Salsa" in name
                    or "Lemons" in name
                    or "Radishes" in name
                    or "Napkins" in name
                    or "Utensils" in name
                    or "Straws" in name
                ):
                    continue


                qty = selection.get(
                    "quantity",
                    1
                )

                menu_items[name] += qty


            # Tips
            for payment in check.get("payments", []):

                total_tips += payment.get(
                    "tipAmount",
                    0.0
                )


    average_ticket = (
        total_revenue / len(orders)
        if orders
        else 0
    )


    return {

        "business_date": business_date,

        "restaurant_guid": restaurant_guid,

        "orders": len(orders),

        "total_revenue": round(
            total_revenue,
            2
        ),

        "net_sales": round(
            total_revenue - total_tax,
            2
        ),

        "tax_collected": round(
            total_tax,
            2
        ),

        "tips": round(
            total_tips,
            2
        ),

        "average_ticket": round(
            average_ticket,
            2
        ),

        "top_items": menu_items.most_common(10)
    }