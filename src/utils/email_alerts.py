# src/utils/email_alerts.py
import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime


def send_email(subject: str, body: str, recipients: list = None):
    sender_email = os.getenv("ALERT_EMAIL")
    password = os.getenv("ALERT_EMAIL_PASSWORD")   # Use Gmail App Password!

    if not sender_email or not password:
        print("⚠️ Email credentials not set in .env")
        return False

    if recipients is None:
        recipients = [sender_email]

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = ", ".join(recipients)
    msg['Subject'] = subject

    msg.attach(MIMEText(body, 'html'))   # or 'plain'

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(sender_email, password)
            server.sendmail(sender_email, recipients, msg.as_string())
        print("✅ Alert email sent!")
        return True
    except Exception as e:
        print(f"❌ Failed to send email: {e}")
        return False