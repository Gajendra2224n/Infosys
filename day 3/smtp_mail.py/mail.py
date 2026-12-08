# sending mail by catch and throw

import smtplib

import ssl
from email.message import EmailMessage
from getpass import getpass

sender = "gajendra2224n@gmail.com" 
receiver = "lalitttkumar07@gmail.com"
password = getpass("zhnb efcg espr pbnj")

msg = EmailMessage()

msg["Subject"] = "Test Email"
msg["From"] = sender
msg["To"] = receiver
msg.set_content("This is a test email sent from Python.")

try:
    context = ssl.create_default_context()
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls(context = context)
        server.login(sender, password)
        server.send_message(msg)
    print("Email sent successfully!")

except smtplib.SMTPAuthenticationError:
    print("Authentication failed. Please check your email and password.")

except(smtplib.SMTPException, OSError) as e:
    print(f"Email Not Send {e}")

#zhnb efcg espr pbnj