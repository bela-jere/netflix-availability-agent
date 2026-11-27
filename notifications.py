import smtplib
import ssl 
import os
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()
gmail_address = os.getenv("GMAIL_ADDRESS")
gmail_app_password = os.getenv("GMAIL_APP_PASSWORD")  

def send_message(movie_name): 
    message = EmailMessage()

    message["subject"] = f"{movie_name} is out on Netflix!"
    message["From"] = gmail_address
    message["To"] = gmail_address
    message.set_content(f"{movie_name} is out!")

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com",465,context=context) as server:
        server.login(gmail_address, gmail_app_password)
        server.send_message(message)
        
    print("Email sent successfully")
