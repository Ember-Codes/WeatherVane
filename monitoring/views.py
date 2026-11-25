from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.utils import timezone
from .models import Device, WeatherReading
from .serializers import DeviceSerializer, WeatherReadingSerializer
from .services import evaluate_reading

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