from django.urls import path

from .views import system_metrics


app_name = "django_sysmon"

urlpatterns = [
    path("metrics/", system_metrics, name="system_metrics"),
]