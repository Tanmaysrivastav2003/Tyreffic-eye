import os
from dotenv import load_dotenv
from twilio.rest import Client

# Load variables from the .env file into the environment
load_dotenv()

# --- Load credentials securely from environment variables ---
ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")
RECIPIENT_PHONE_NUMBER = os.getenv("RECIPIENT_PHONE_NUMBER")

def send_alert(location="Unknown Location"):
    """
    Sends an SMS alert using the Twilio API.
    """
    # Check if all credentials are loaded
    if not all([ACCOUNT_SID, AUTH_TOKEN, TWILIO_PHONE_NUMBER, RECIPIENT_PHONE_NUMBER]):
        print("Error: Twilio credentials not found in .env file.")
        return False

    try:
        client = Client(ACCOUNT_SID, AUTH_TOKEN)
        message_body = (
            f"EMERGENCY ALERT: An accident has been detected at {location}. "
            "Authorities have been notified. Please dispatch resources immediately."
        )
        message = client.messages.create(
            body=message_body,
            from_=TWILIO_PHONE_NUMBER,
            to=RECIPIENT_PHONE_NUMBER
        )
        print(f"Alert sent successfully! Message SID: {message.sid}")
        return True
    except Exception as e:
        print(f"Failed to send alert: {e}")
        return False

# This block is for testing the function directly
if __name__ == "__main__":
    print("Sending a test alert...")
    send_alert(location="CCTV Camera #4 - Main Street Junction")