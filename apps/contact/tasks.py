from celery import shared_task
from django.conf import settings
from django.core.mail import send_mail
@shared_task
def send_contact_notification(subject, message):
    if not settings.CONTACT_RECEIVER_EMAIL:
        return 'receiver email missing'
    send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [settings.CONTACT_RECEIVER_EMAIL], fail_silently=True)
    return 'sent'
