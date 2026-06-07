import smtplib

from email.mime.text import MIMEText

# =========================
# SEND EMAIL ALERT
# =========================

def send_email_alert(

    consumer_id,
    probability

):

    sender_email = "your_email@gmail.com"

    sender_password = "your_app_password"

    receiver_email = "receiver_email@gmail.com"

    subject = "⚠ Energy Theft Detection Alert"

    body = f"""

    ALERT GENERATED

    Suspicious smart meter activity detected.

    Consumer ID:
    {consumer_id}

    Fraud Probability:
    {probability:.2f}%

    Immediate inspection recommended.

    AI Smart Grid Monitoring System

    """

    message = MIMEText(body)

    message["Subject"] = subject

    message["From"] = sender_email

    message["To"] = receiver_email

    try:

        server = smtplib.SMTP(
            "smtp.gmail.com",
            587
        )

        server.starttls()

        server.login(
            sender_email,
            sender_password
        )

        server.sendmail(
            sender_email,
            receiver_email,
            message.as_string()
        )

        server.quit()

        print(
            "Email Alert Sent Successfully"
        )

    except Exception as e:

        print(
            "Email Error:",
            e
        )