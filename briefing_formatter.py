def format_executive_briefing(data):

    report = []


    # =========================
    # HEADER
    # =========================

    report.append(
        f"REGIONAL BRIEFING - {data['date']}"
    )


    # =========================
    # PERFORMANCE
    # =========================

    performance = data["regional_performance"]


    report.append(
        f"""
PERFORMANCE:

Revenue: ${performance['revenue']:,.2f}

Average Ticket: ${performance['average_ticket']:,.2f}

Labor Hours: {performance['labor_hours']:,.2f}

Overtime: {performance['overtime_hours']:,.2f}
"""
    )



    # =========================
    # WINS
    # =========================

    report.append(
        "\nWINS:"
    )


    for win in data["wins"]:

        report.append(
            f"✅ {win}"
        )



    # =========================
    # CONCERNS
    # =========================

    report.append(
        "\nCONCERNS:"
    )


    for concern in data["concerns"]:

        report.append(
            f"⚠️ {concern}"
        )



    # =========================
    # ACTION PLAN
    # =========================

    report.append(
        "\nACTION PLAN:"
    )


    for action in data["action_plan"]:

        report.append(
            f"""

{action['priority']} - {action['store']}

Action:
{action['action']}
"""
        )



    # =========================
    # MANAGER COACHING
    # =========================

    report.append(
        "\nMANAGER COACHING:"
    )


    for coach in data["manager_coaching"]:

        report.append(
            f"""

{coach['store']}

Conversation:
{coach['conversation']}

Goal:
{coach['goal']}
"""
        )



    return "\n".join(report)