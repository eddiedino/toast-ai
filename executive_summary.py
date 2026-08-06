from manager_dashboard import get_manager_dashboard
from trend_analysis import get_trend_analysis
from manager_coaching import generate_manager_coaching
from briefing_formatter import format_executive_briefing



def get_executive_summary(
    current_date,
    previous_date
):

    dashboard = get_manager_dashboard(
        current_date
    )


    trend = get_trend_analysis(
        previous_date,
        current_date
    )


    summary = dashboard.get(
        "summary",
        {}
    )


    wins = []

    concerns = []

    focus = []



    # ===================
    # PERFORMANCE WINS
    # ===================

    top_stores = dashboard.get(
        "top_stores",
        []
    )


    if top_stores:

        top_store = top_stores[0]

        wins.append(
            f"{top_store['store']} led the region with "
            f"${top_store['revenue']:,.2f} revenue "
            f"and {top_store['orders']} orders."
        )



    best_efficiency = dashboard.get(
        "best_efficiency",
        []
    )


    if best_efficiency:

        best_eff = best_efficiency[0]

        wins.append(
            f"{best_eff['store']} achieved the best labor efficiency "
            f"at ${best_eff['revenue_per_labor_hour']}/labor hour."
        )



    # FIXED - SAFE TREND LOOKUP

    ticket_change = trend.get(
        "average_ticket",
        {}
    ).get(
        "change",
        0
    )


    if ticket_change > 0:

        wins.append(
            f"Average ticket improved by "
            f"${ticket_change:.2f} compared to the previous day."
        )



    # ===================
    # CONCERNS
    # ===================

    revenue_change = trend.get(
        "revenue",
        {}
    ).get(
        "change",
        0
    )


    if revenue_change < 0:

        concerns.append(
            f"Revenue decreased ${abs(revenue_change):,.2f} "
            f"compared to previous day."
        )



    overtime_change = trend.get(
        "overtime",
        {}
    ).get(
        "change",
        0
    )


    if overtime_change > 0:

        concerns.append(
            f"Overtime increased by "
            f"{overtime_change:.2f} hours."
        )



    # ===================
    # PRIORITY ISSUES
    # ===================

    priority_actions = dashboard.get(
        "priority_actions",
        []
    )


    for action in priority_actions:

        concerns.append(
            f"{action['store']}: "
            + ", ".join(
                action.get(
                    "issues",
                    []
                )
            )
        )



    # ===================
    # ACTION PLAN
    # ===================

    for action in priority_actions:

        focus.append({

            "store": action["store"],

            "priority": action["priority"],

            "action": action.get(
                "recommended_action",
                "Review store execution."
            )

        })



    # ===================
    # MANAGER COACHING
    # ===================

    coaching = generate_manager_coaching(
        priority_actions
    )



    # ===================
    # FINAL REPORT DATA
    # ===================

    result = {

        "date": current_date,


        "regional_performance": {

            "revenue": summary.get(
                "revenue",
                0
            ),

            "average_ticket": summary.get(
                "average_ticket",
                0
            ),

            "labor_hours": summary.get(
                "labor_hours",
                0
            ),

            "overtime_hours": summary.get(
                "overtime_hours",
                0
            )

        },


        "trend_vs_previous_day": trend,


        "wins": wins,


        "concerns": concerns[:5],


        "action_plan": focus[:5],


        "manager_coaching": coaching

    }



    # ===================
    # FORMAT OUTPUT
    # ===================

    return format_executive_briefing(
        result
    )