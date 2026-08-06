def generate_opportunities(
    sales,
    labor,
    menu,
    hourly
):

    opportunities = []


    # Average ticket opportunity
    target_ticket = 25
    current_ticket = sales["average_ticket"]

    if current_ticket < target_ticket:

        gap = target_ticket - current_ticket

        potential_revenue = (
            gap * sales["orders"]
        )

        opportunities.append({
            "area": "Average Ticket",
            "issue": f"Average ticket is ${gap:.2f} below target.",
            "potential_daily_revenue": round(
                potential_revenue,
                2
            ),
            "action": 
                "Promote combos, drinks, and add-ons."
        })


    # Labor opportunity
    overtime = labor["overtime_hours"]

    if overtime > 5:

        opportunities.append({
            "area": "Labor",
            "issue": f"{overtime:.2f} overtime hours worked.",
            "action":
                "Review scheduling and shift coverage."
        })


    # Menu opportunity
    top_items = menu.get("top_items", [])

    if top_items:

        opportunities.append({
            "area": "Menu",
            "issue":
                f"{top_items[0][0]} is your strongest seller.",
            "action":
                "Ensure inventory and prep match demand."
        })


    # Peak hour opportunity
    busiest = hourly.get("busiest_hour")

    if busiest:

        opportunities.append({
            "area": "Staffing",
            "issue":
                f"Highest demand occurs at {busiest}:00.",
            "action":
                "Schedule strongest team during peak period."
        })


    return opportunities