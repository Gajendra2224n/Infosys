#Sending mail using SMTP
import smtplib 

#smtlib -> Simple Mail Transfer Protocol

sender = "gajendra2224n@gmail.com"
receiver = "lalitttkumar07@gmail.com"
password="your password please"
message= "Subject : test email \n\nThis is a test email.    "


server = smtplib.SMTP('smtp.gmail.com', 587)
server.starttls()
server.login(sender, password)
server.sendmail(sender, receiver, message)  # Send the email

server.quit()  # Close the connection
print("Email sent successfully!") 



