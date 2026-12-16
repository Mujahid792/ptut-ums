# from decouple import config
# from .models import Notification
# from django.core.mail import send_mail
# from django.conf import settings
#
#
# def send_email_notification(to_email, subject, message):
#     print(f"[EMAIL] Attempting send to {to_email}")
#     try:
#         send_mail(
#             subject=subject,
#             message=message,
#             from_email=settings.DEFAULT_FROM_EMAIL,
#             recipient_list=[to_email],
#             fail_silently=False,
#         )
#         print(f"[EMAIL] Sent successfully to {to_email}")
#         return True
#     except Exception as e:
#         print(f"[EMAIL] FAILED for {to_email}: {e}")
#         return False
#
#
# def notify_user(user, title, message, email=False):
#     # 1. Always save the In-App Notification
#     Notification.objects.create(user=user, title=title, message=message)
#     print(f"🔔 In-App Notification created for {user.username}: {title}")
#
#     # 2. Send Email if requested
#     if email and user.email:
#         send_email_notification(
#             to_email=user.email,
#             subject=f"[PTUT-UMS] {title}",
#             message=message
#         )
#     elif email:
#         print(f"⚠️ Email requested for {user.username}, but no email found.")

from .models import Notification

def notify_user(user, title, message, email=False):
    """Create an in-app notification only. Email is disabled."""
    Notification.objects.create(user=user, title=title, message=message)