from django.contrib import admin
from .models import Device, WeatherReading, Alert, Subscription

@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "location",
        "enabled",
        "online_status",
        "last_seen",
        "sample_interval",
        "created_at"
    )

    @admin.display(
        boolean=True,
        description="Online"
    )
    def online_status(self, obj):
        return obj.is_online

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

@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = (
        "email",
        "location",
        "enabled",
        "created_at"
    )

    list_filter = (
        "location",
        "enabled"
    )

    search_fields = (
        "email",
        "location"
    )