from django.urls import path
from .consumer import IngestConsumer, SubscribeConsumer

websocket_urlpatterns = [
    path("ws/ingest/", IngestConsumer.as_asgi()),
    path("ws/subscribe/", SubscribeConsumer.as_asgi()),
]