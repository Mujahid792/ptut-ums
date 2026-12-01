from decouple import config
from .models import Notification

try:
    from twilio.rest import Client
except ImportError:
    Client = None


def send_sms(to_number: str, body: str) -> bool:
    sid = config("TWILIO_ACCOUNT_SID", default="")
    token = config("TWILIO_AUTH_TOKEN", default="")
    from_num = config("TWILIO_PHONE_NUMBER", default="")
    if not (sid and token and from_num and Client):
        return False
    try:
        Client(sid, token).messages.create(to=to_number, from_=from_num, body=body)
        return True
    except Exception:
        return False


def notify_user(user, title, message, sms=False):
    Notification.objects.create(user=user, title=title, message=message)
    if sms and getattr(user, "phone", ""):
        send_sms(user.phone, f"[PTUT-UMS] {title}: {message}")