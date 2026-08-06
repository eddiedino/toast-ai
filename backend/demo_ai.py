def demo_regional_ai(question, stores):

    if isinstance(stores, dict) and "stores" in stores:
        stores = stores["stores"]

    if not stores:
        return "No store data available."


    highest_ot = max(
        stores,
        key=lambda x: x.get("overtime_hours",0)
    )


    highest_revenue = max(
        stores,
        key=lambda x: x.get("revenue",0)
    )


    lowest_ticket = min(
        stores,
        key=lambda x: x.get("average_ticket",999)
    )


    if "attention" in question.lower():

        return f"""
🚨 Store Attention Report

Store needing attention:
{highest_ot['store']}

Reason:
- Overtime: {highest_ot['overtime_hours']} hours
- Labor Cost: ${highest_ot['labor_cost']}
- Revenue: ${highest_ot['revenue']}

Recommended Action:
Review staffing schedules and reduce unnecessary overtime.
"""


    if "performance" in question.lower():

        return f"""
📊 Regional Performance Briefing

Top Performer:
{highest_revenue['store']}

Revenue:
${highest_revenue['revenue']}

Orders:
{highest_revenue['orders']}

Recommendation:
Analyze what this store is doing differently and replicate best practices.
"""


    if "sales" in question.lower():

        return f"""
💰 Sales Opportunity Report

Opportunity Store:
{lowest_ticket['store']}

Average Ticket:
${lowest_ticket['average_ticket']}

Recommendation:
Focus on upselling, bundles, and increasing average order value.
"""


    if "labor" in question.lower():

        return f"""
👥 Labor Analysis

Highest Labor Concern:
{highest_ot['store']}

Overtime:
{highest_ot['overtime_hours']} hours

Recommendation:
Optimize scheduling and shift coverage.
"""


    return """
Regional AI completed analysis.

Review store performance metrics,
labor efficiency, and sales opportunities.
"""