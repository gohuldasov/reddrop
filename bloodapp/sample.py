import os
from twilio.rest import Client
def send_otp_phone():
   
    account_sid = os.environ.get("TWILIO_ACCOUNT_SID", "")
    auth_token = os.environ.get("TWILIO_AUTH_TOKEN", "")
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        from_='+12292645797',
        body='hello',
        to='+917356560784'
    )
    print(message.sid)

send_otp_phone()