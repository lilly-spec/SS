import random
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# --------------------------
# SET YOUR EMAIL CREDENTIALS
# --------------------------
sender_email = "wa****0@gmail.com"      #  Put your email here
sender_password = "lnum*******qoju"  #  Use App Password if Gmail + 2FA

class SecretSanta:
    def __init__(self):
        # name: [email, wishlist]
        self.info = {
            "W***u": ["lil****@outlook.com"],
            "M**m": ["m***0@gmail.com"]
        }
        self.selection = {}

    def assign(self):
        names = list(self.info.keys())
        receivers = names[:]

        # Keep shuffling until no one gets themselves
        while True:
            random.shuffle(receivers)
            if all(giver != receiver for giver, receiver in zip(names, receivers)):
                break

        self.selection = dict(zip(names, receivers))

    def send_emails(self):
        try:
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(sender_email, sender_password)
            print("SMTP login successful.\n")

            for giver, receiver in self.selection.items():
                recipient_email = self.info[giver][0]

                msg = MIMEMultipart()
                msg['From'] = sender_email
                msg['To'] = recipient_email
                msg['Subject'] = 'YOUR SECRET SANTA ASSIGNMENT '

                body = (
                    f"Hi {giver},\n\n"
                    f"You are the Secret Santa for **{receiver}**! \n\n"
                    f"Have fun and keep it a surprise! "
                )

                msg.attach(MIMEText(body, 'plain'))
                server.sendmail(sender_email, recipient_email, msg.as_string())
                print(f"✅ Email sent to {giver} ({recipient_email})")

            server.quit()

        except Exception as e:
            print(f"\n❌ Error sending emails: {e}")

    def start(self):
        self.assign()
        self.send_emails()

if __name__ == '__main__':
    secret_santa = SecretSanta()
    secret_santa.start()
