from sales import get_sales_report


def get_menu_analysis(business_date):

    sales = get_sales_report(business_date)

    items = sales.get("top_items", [])

    insights = []

    if items:
        top_item = items[0]
        insights.append(
            f"Top selling item was {top_item[0]} with {top_item[1]} sold."
        )

    if len(items) >= 3:
        insights.append(
            f"Top 3 items generated the most customer demand."
        )

    return {
        "business_date": business_date,
        "top_items": items,
        "insights": insights
    }