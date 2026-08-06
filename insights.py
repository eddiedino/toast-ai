def generate_insights(summary):
    insights = []

    labor_percent = summary["labor_percent"]

    if labor_percent < 30:
        insights.append("✅ Labor finished below the 30% target.")
    elif labor_percent < 35:
        insights.append("🟡 Labor was slightly above the ideal target.")
    else:
        insights.append("🔴 Labor was very high today.")

    insights.append(
        f"🕒 Busiest hour was {summary['busiest_hour']}:00."
    )

    insights.append(
        f"💵 Average ticket was ${summary['average_ticket']:.2f}."
    )

    if summary["card_sales"] > summary["cash_sales"]:
        insights.append("💳 Card sales exceeded cash sales.")
    else:
        insights.append("💵 Cash sales exceeded card sales.")

    return insights