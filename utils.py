import smtplib
from email.mime.text import MIMEText
from config import EMAIL_ADDRESS, EMAIL_PASSWORD, EMAIL_TO
from typing import Union, List

# ---------------------------
# ASSERT ENV VARIABLES ARE SET
# ---------------------------
assert EMAIL_ADDRESS is not None, "EMAIL_ADDRESS not set in environment"
assert EMAIL_PASSWORD is not None, "EMAIL_PASSWORD not set in environment"
assert EMAIL_TO is not None, "EMAIL_TO not set in environment"

def send_email(subject: str, message: str, recipients: Union[str, List[str]] = EMAIL_TO) -> None:
    """
    Sends an email notification.
    Used for trade alerts, stop-loss triggers, and system messages.

    Args:
        subject (str): Email subject line
        message (str): Email body content
        recipients (str | List[str]): Recipient email address or list of addresses
    """

    if isinstance(recipients, str):
        recipients = [recipients]

    msg = MIMEText(message)
    msg["Subject"] = subject
    msg["From"] = EMAIL_ADDRESS  # type: ignore
    msg["To"] = ", ".join(recipients)

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)  # type: ignore
            server.send_message(msg)
            print(f"Email sent to: {', '.join(recipients)}")
    except Exception as e:
        print(f"Email failed: {e}")
