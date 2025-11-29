
import smtplib
from email.message import EmailMessage
SENDER = '7udaysharma@gmail.com'
RECEIVER = "7udaysharma@gmail.com"
PASSWORD ="mcxt dxyd qpdg parr"#gmail password created for specific app
def send_email(image_with_object):
    print("Sending email")
    email_message = EmailMessage()
    email_message["Subject"] = "A new customer showed up"
    email_message.set_content("Hey! We just saw a new customer")

    with open(image_with_object, "rb") as file:
        content = file.read()
    email_message.add_attachment(content, maintype="image", subtype="png", filename=image_with_object)
    gmail = smtplib.SMTP("smtp.gmail.com", 587)
    gmail.ehlo()
    gmail.starttls()
    gmail.login(SENDER, PASSWORD)
    gmail.sendmail(SENDER,RECEIVER,email_message.as_string())
    gmail.quit()
    print("Email sent")


