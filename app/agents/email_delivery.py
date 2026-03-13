import smtplib

class EmailDeliveryAgent:

    def send_email(self, to_email: str, message: str):
        # placeholder example
        print("Sending email to:", to_email)
        print(message)

        return {"status": "sent"}