from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404, render
from django.utils import timezone
from .models import Device, WeatherReading, Alert
from .serializers import DeviceSerializer, WeatherReadingSerializer
from .services import evaluate_reading
import json

@api_view(["POST"])
def create_reading(request):
    serializer = WeatherReadingSerializer(
        data=request.data
    )

    if serializer.is_valid():
        reading = serializer.save()
        evaluate_reading(reading)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(["POST"])
def device_heartbeat(request, device_id):
    device = get_object_or_404(
        Device,
        pk=device_id
    )

    device.last_seen = timezone.now()
    device.save()

    return Response(
        {
            "status": "online",
            "device_id": device.id,
            "last_seen": device.last_seen
        }
    )

@api_view(["GET"])
def device_config(request, device_id):
    device = get_object_or_404(
        Device,
        pk=device_id
    )

    serializer = DeviceSerializer(device)

    return Response(serializer.data)

@api_view(["GET"])
def current_reading(request):
    reading = (
        WeatherReading.objects
        .order_by("-timestamp")
        .first()
    )

    if reading is None:
        return Response(
            {"error": "No readings found"},
            status=status.HTTP_404_NOT_FOUND,
        )
    
    serializer = WeatherReadingSerializer(reading)

    return Response(serializer.data)

@api_view(["GET"])
def reading_history(request):
    readings = (
        WeatherReading.objects
        .order_by("-timestamp")
    )

    serializer = WeatherReadingSerializer(
        readings,
        many=True
    )

    return Response(serializer.data)

def dashboard(request):
    latest_reading = (
        WeatherReading.objects
        .order_by("-timestamp")
        .first()
    )

    readings = (
        WeatherReading.objects
        .order_by("timestamp")
    )

    devices = Device.objects.all()

    alerts = (
        Alert.objects
        .order_by("-created_at")[:10]
    )

    chart_labels = []

    datasets = []

    colors = [
        "#0d6efd",
        "#dc3545",
        "#198754",
        "#fd7e14",
        "#6f42c1"
    ]

    for index, device in enumerate(devices):
        device_readings = (
            WeatherReading.objects
            .filter(device=device)
            .order_by("timestamp")
        )

        if not chart_labels:
            chart_labels = [
                reading.timestamp.strftime("%H:%M")
                for reading in device_readings
            ]

        datasets.append(
            {
            "label": device.name,
            "data": [
                reading.temperature
                for reading in device_readings
            ],

            "borderColor":
                colors[index % len(colors)],

            "tension": 0.3
            }
        )

    context = {
        "latest_reading": latest_reading,
        "devices": devices,
        "alerts": alerts,

        "chart_labels": json.dumps(
            chart_labels
        ),

        "chart_datasets": json.dumps(
            datasets
        )
    }

    return render(
        request,
        "dashboard.html",
        context
    )