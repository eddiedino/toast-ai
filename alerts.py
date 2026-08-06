def generate_alerts(sales, labor, menu, hourly):

    alerts = []


    # Average ticket alert
    if sales["average_ticket"] < 25:
        difference = 25 - sales["average_ticket"]

        alerts.append(
            f"Average ticket is ${difference:.2f} below target. "
            "Consider combos, drinks, and add-ons."
        )


    # Overtime alert
    if labor["overtime_hours"] > 2:
        alerts.append(
            f"Overtime is elevated at {labor['overtime_hours']:.2f} hours. "
            "Review scheduling."
        )
    else:
        alerts.append(
            "Labor overtime is controlled."
        )


    # Menu alert
    top_items = menu.get("top_items", [])

    if top_items:

        top_item = top_items[0]

        alerts.append(
            f"{top_item[0]} is driving demand with "
            f"{top_item[1]} sold. Verify prep levels."
        )


    # Peak hour alert
    busiest = hourly.get("busiest_hour")

    if busiest:
        alerts.append(
            f"Peak sales occurred at {busiest}:00. "
            "Ensure strongest staffing coverage during this period."
        )


    return alerts