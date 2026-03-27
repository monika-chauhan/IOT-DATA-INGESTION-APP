import os

# STEP 1: Set settings module FIRST
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

#STEP 2: Setup Django
import django
django.setup()

#STEP 3: Now import Django/Channels stuff
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter

from websocket.routing import websocket_urlpatterns
from websocket.middleware import JWTAuthMiddleware


application = ProtocolTypeRouter({
    "http": get_asgi_application(),

    "websocket": JWTAuthMiddleware(
        URLRouter(websocket_urlpatterns)
    ),
})