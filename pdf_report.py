from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf_report(
    dashboard,
    filename
):

    doc = SimpleDocTemplate(
        filename
    )

    styles = getSampleStyleSheet()

    content = []


    # TITLE

    content.append(
        Paragraph(
            f"Toast AI Regional Dashboard - {dashboard['date']}",
            styles["Title"]
        )
    )

    content.append(
        Spacer(1,20)
    )


    # SCORECARD

    score = dashboard["regional_scorecard"]


    content.append(
        Paragraph(
            "PERFORMANCE",
            styles["Heading2"]
        )
    )


    performance = f"""
    Revenue: ${score['revenue']:,.2f}<br/>
    Stores: {score['stores']}<br/>
    Average Ticket: ${score['average_ticket']:.2f}<br/>
    Labor Hours: {score['labor_hours']}<br/>
    Overtime: {score['overtime_hours']}
    """


    content.append(
        Paragraph(
            performance,
            styles["BodyText"]
        )
    )


    content.append(
        Spacer(1,20)
    )


    # PRIORITY ACTIONS

    content.append(
        Paragraph(
            "PRIORITY ACTIONS",
            styles["Heading2"]
        )
    )


    for action in dashboard["priority_actions"]:

        text = f"""
        <b>{action['priority']} - {action['store']}</b><br/>
        
        Issues:<br/>
        {', '.join(action['issues'])}<br/><br/>
        
        Action:<br/>
        {action['recommended_action']}
        """

        content.append(
            Paragraph(
                text,
                styles["BodyText"]
            )
        )

        content.append(
            Spacer(1,15)
        )


    # EXECUTIVE SUMMARY

    content.append(
        Paragraph(
            "EXECUTIVE SUMMARY",
            styles["Heading2"]
        )
    )


    summary = dashboard["executive_summary"].replace(
        "\n",
        "<br/>"
    )


    content.append(
        Paragraph(
            summary,
            styles["BodyText"]
        )
    )


    doc.build(
        content
    )


    return filename