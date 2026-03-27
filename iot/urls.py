from django.urls import path
from .views import (
    IoTDataIngestView,
    LatestIoTDataView,
    HistoryIoTDataView
)

urlpatterns = [
    path("data", IoTDataIngestView.as_view()),

    path("users/<str:user_id>/iot/latest", LatestIoTDataView.as_view()),
    path("users/<str:user_id>/iot/history", HistoryIoTDataView.as_view()),
]