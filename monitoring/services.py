from django.conf import settings
from django.core.mail import send_mail
from .models import Alert, Subscription

def evaluate_reading(reading):
    print("EVALUATE")
    if reading.temperature > 90:
        alert = Alert.objects.create(
            device=reading.device,
            alert_type="HIGH_TEMP",
            message=(
                f"Temperature exceeded threshold: "
                f"{reading.temperature}"
            )
        )
        send_alert_email(alert)


def send_alert_email(alert):
    subscriptions = Subscription.objects.filter(
        location=alert.device.location,
        enabled=True
    )

    recipients = [
        subscription.email
        for subscription in subscriptions
    ]

    if not recipients:
        return

    send_mail(
        subject=(
            f"WeatherVane Alert - "
            f"{alert.alert_type}"
        ),
        message=alert.message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=recipients,
        fail_silently=False
    )

    alert.sent = True
    alert.save()