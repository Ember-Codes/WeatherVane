from django.contrib import admin
from .models import Device, WeatherReading, Alert

@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "location",
        "enabled",
        "sample_interval",
        "created_at"
    )

@admin.register(WeatherReading)
class WeatherReadingAdmin(admin.ModelAdmin):
    list_display = (
        "device",
        "temperature",
        "humidity",
        "pressure",
        "timestamp",
    )

    list_filter = ("device",)

@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = (
        "device",
        "alert_type",
        "sent",
        "created_at",
    )

    list_filter = (
        "alert_type",
        "sent",
    )