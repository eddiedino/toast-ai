import smtplib
import os

from email.message import EmailMessage
from dotenv import load_dotenv


load_dotenv()


def send_email_report(
    pdf_file,
    recipient
):

    sender = os.getenv(
        "EMAIL_USER"
    )

    password = os.getenv(
        "EMAIL_PASSWORD"
    )


    if not sender or not password:
        raise Exception(
            "Missing EMAIL_USER or EMAIL_PASSWORD in .env"
        )


    msg = EmailMessage()

    msg["Subject"] = (
        "Toast AI Regional Report"
    )

    msg["From"] = sender

    msg["To"] = recipient


    msg.set_content(
        """
Toast AI Regional Performance Report attached.

This report includes:
- Regional performance
- Store rankings
- Priority actions
- Executive summary
- Manager coaching

Generated automatically by Toast AI.
"""
    )


    with open(
        pdf_file,
        "rb"
    ) as file:

        pdf_data = file.read()

        filename = os.path.basename(
            pdf_file
        )


    msg.add_attachment(
        pdf_data,
        maintype="application",
        subtype="pdf",
        filename=filename
    )


    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465
    ) as smtp:

        smtp.login(
            sender,
            password
        )

        smtp.send_message(
            msg
        )


    return "Email sent successfully"