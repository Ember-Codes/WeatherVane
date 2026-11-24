from django.urls import path
from .views import create_reading

urlpatterns = [
    path(
        "readings/",
        create_reading,
        name="create-reading"
    )
]