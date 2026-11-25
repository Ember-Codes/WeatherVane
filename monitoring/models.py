from django.db import models
from django.utils import timezone

class Device(models.Model):
    name = models.CharField(max_length=100)

    location = models.CharField(
        max_length=100,
        blank=True
    )

    api_key = models.CharField(
        max_length=100,
        unique=True
    )

    sample_interval = models.IntegerField(
        default=300
    )

    enabled = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    last_seen = models.DateTimeField(
        null=True,
        blank=True
    )

    @property
    def is_online(self):
        if not self.last_seen:
            return False

        age = timezone.now() - self.last_seen

        return age.total_seconds() < 60

    def __str__(self):
        return self.name

class WeatherReading(models.Model):
    device = models.ForeignKey(
        Device,
        on_delete=models.CASCADE
    )

    temperature = models.FloatField()
    humidity = models.FloatField()
    pressure = models.FloatField()

    timestamp = models.DateTimeField(
        auto_now_add=True
    )

class Alert(models.Model):
    device = models.ForeignKey(
        Device,
        on_delete=models.CASCADE
    )

    alert_type = models.CharField(
        max_length=50
    )

    message = models.TextField()

    sent = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.alert_type

class Subscription(models.Model):
    location = models.CharField(
        max_length=100
    )
    
    email = models.EmailField()

    enabled = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return (
            f"{self.email} -> "
            f"{self.location}"
        )