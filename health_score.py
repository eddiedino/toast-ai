def calculate_health_score(
    sales,
    labor,
    menu,
    hourly
):

    score = 100
    strengths = []
    issues = []


    # SALES SCORE

    if sales["average_ticket"] >= 25:
        strengths.append(
            "Average ticket is strong."
        )
    else:
        score -= 5
        issues.append(
            "Average ticket is below target."
        )


    if sales["total_revenue"] >= 5000:
        strengths.append(
            "Revenue target achieved."
        )
    else:
        score -= 5
        issues.append(
            "Revenue below target."
        )


    # LABOR SCORE

    overtime = labor["overtime_hours"]

    if overtime <= 2:
        strengths.append(
            "Overtime is controlled."
        )
    else:
        score -= 10
        issues.append(
            f"Overtime is high at {overtime:.2f} hours."
        )


    # MENU SCORE

    top_items = menu.get("top_items", [])

    if len(top_items) >= 5:
        strengths.append(
            "Menu demand is healthy."
        )
    else:
        score -= 5
        issues.append(
            "Limited menu performance data."
        )


    # Convert score to grade

    if score >= 95:
        grade = "A+"
    elif score >= 90:
        grade = "A"
    elif score >= 85:
        grade = "B+"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    else:
        grade = "Needs Attention"


    return {
        "score": score,
        "grade": grade,
        "strengths": strengths,
        "issues": issues
    }