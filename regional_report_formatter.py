def format_regional_dashboard(data):

    report = []

    report.append(
        f"""
REGIONAL DASHBOARD - {data['date']}

PERFORMANCE

Revenue:
${data['regional_scorecard']['revenue']:,.2f}

Stores:
{data['regional_scorecard']['stores']}

Average Ticket:
${data['regional_scorecard']['average_ticket']}

Labor Hours:
{data['regional_scorecard']['labor_hours']}

Overtime:
{data['regional_scorecard']['overtime_hours']}


TOP STORES
"""
    )


    for store in data["top_stores"]:

        report.append(
            f"""
{store['store']}

Revenue:
${store['revenue']:,.2f}

Orders:
{store['orders']}

Ticket:
${store['average_ticket']}

"""
        )


    report.append(
        """
PRIORITY ACTIONS
"""
    )


    for action in data["priority_actions"]:

        report.append(
            f"""
{action['priority']}

{action['store']}

Issues:
{", ".join(action['issues'])}

Action:
{action['recommended_action']}

"""
        )


    report.append(
        "\nEXECUTIVE SUMMARY\n"
    )


    report.append(
        data["executive_summary"]
    )


    return "\n".join(report)