from django.urls import path
from .views import create_reading, device_config, current_reading, reading_history, device_heartbeat, dashboard

urlpatterns = [

    path(
        "",
        dashboard,
        name="dashboard"
    ),

    path(
        "readings/",
        create_reading,
        name="create-reading"
    ),

    path(
        "readings/current/",
        current_reading,
        name="current-reading"
    ),

    path(
        "readings/history/",
        reading_history,
        name="reading-history"
    ),

    path(
        "devices/<int:device_id>/config/",
        device_config,
        name="device-config"
    ),

    path(
        "devices/<int:device_id>/heartbeat/",
        device_heartbeat,
        name="device-heartbeat"
    )
]