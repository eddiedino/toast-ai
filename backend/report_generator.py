from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def create_report(filename, priority, top, opportunity):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    content = []


    content.append(
        Paragraph(
            "🌮 Tacos La Villa<br/>Toast AI Operations Report",
            styles["Title"]
        )
    )

    content.append(Spacer(1,20))


    content.append(
        Paragraph(
            f"""
            <b>🚨 Store Needing Attention</b><br/><br/>

            Store:<br/>
            {priority['store']}<br/><br/>

            Overtime:
            {priority['overtime_hours']} hrs<br/>

            Labor Cost:
            ${priority['labor_cost']}<br/><br/>

            Recommendation:
            Review staffing levels and overtime usage.
            """,
            styles["Normal"]
        )
    )


    content.append(Spacer(1,25))


    content.append(
        Paragraph(
            f"""
            <b>🏆 Top Performing Store</b><br/><br/>

            Store:<br/>
            {top['store']}<br/><br/>

            Revenue:
            ${top['revenue']}<br/>

            Orders:
            {top['orders']}
            """,
            styles["Normal"]
        )
    )


    content.append(Spacer(1,25))


    content.append(
        Paragraph(
            f"""
            <b>⚠ Sales Opportunity</b><br/><br/>

            Store:<br/>
            {opportunity['store']}<br/><br/>

            Average Ticket:
            ${opportunity['average_ticket']}<br/><br/>

            Recommendation:
            Focus on increasing average transaction value.
            """,
            styles["Normal"]
        )
    )


    content.append(Spacer(1,25))


    content.append(
        Paragraph(
            """
            <b>🤖 AI Summary</b><br/><br/>

            Review operational efficiency, labor usage,
            and sales opportunities to improve performance.
            """,
            styles["Normal"]
        )
    )


    doc.build(content)


    return filename