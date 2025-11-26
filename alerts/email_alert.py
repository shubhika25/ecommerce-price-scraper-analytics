import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

SENDER_EMAIL = "yourgmail@gmail.com"
SENDER_PASSWORD = "your-app-password"
RECEIVER_EMAIL = "yourgmail@gmail.com"

def send_price_alert(product_name, today_price, yesterday_price, drop_percentage):
    subject = f"Price Drop Alert: {product_name}"

    body = f"""
    PRICE DROP DETECTED 🚨

    Product: {product_name}
    Yesterday Price: ₹{yesterday_price}
    Today Price: ₹{today_price}

    Drop: {drop_percentage:.2f} %

    Recommendation: Check the product immediately.
    """

    msg = MIMEMultipart()
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain"))

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(SENDER_EMAIL, SENDER_PASSWORD)
    server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, msg.as_string())
    server.quit()

    print("Email alert sent!")
