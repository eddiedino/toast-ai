from regional_dashboard import get_regional_dashboard
from pdf_report import generate_pdf_report
from email_report import send_email_report


def send_regional_report(
    current_date,
    previous_date,
    recipient
):

    print("Generating regional dashboard...")


    dashboard = get_regional_dashboard(
        current_date,
        previous_date
    )


    filename = (
        f"Toast_AI_Regional_Report_{current_date}.pdf"
    )


    print("Creating PDF...")


    generate_pdf_report(
        dashboard,
        filename
    )


    print("Sending email...")


    result = send_email_report(
        filename,
        recipient
    )


    return {

        "status": "success",

        "date": current_date,

        "pdf": filename,

        "email_result": result

    }