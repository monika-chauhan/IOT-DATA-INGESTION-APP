from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from urllib.parse import parse_qs
import json

from iot.services import IoTService
from urllib.parse import parse_qs
from .utils import get_safe_group_name



from channels.generic.websocket import AsyncWebsocketConsumer
from urllib.parse import parse_qs
import json


class SubscribeConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        try:
            user = self.scope.get("user")

            if not user or user.is_anonymous:
                await self.close()
                return

            query_string = self.scope["query_string"].decode()
            query_params = parse_qs(query_string)

            raw_user_id = query_params.get("user_id", [None])[0]

            if not raw_user_id:
                await self.close()
                return

            # Strict safe group name
            safe_id = "".join(
                c for c in str(raw_user_id)
                if c.isalnum() or c in "_-."
            )

            group_name = ("user_" + safe_id)[:80]

            if not group_name or len(group_name) >= 100:
                await self.close()
                return

            self.group_name = group_name
            print(group_name, type(group_name), len(group_name))
            await self.channel_layer.group_add(
                self.group_name,
                self.channel_name
            )

            await self.accept()

        except Exception:
            await self.close()

    async def disconnect(self, close_code):
        if hasattr(self, "group_name"):
            await self.channel_layer.group_discard(
                self.group_name,
                self.channel_name
            )

    async def send_data(self, event):
        await self.send(text_data=json.dumps(event["data"]))


class IngestConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        user = self.scope.get("user")

        if not user or user.is_anonymous:
            await self.close()
            return

        await self.accept()

    async def receive(self, text_data):
        try:
            data = json.loads(text_data)

            raw_user_id = data.get("user_id")

            if not raw_user_id:
                raise ValueError("user_id is required")

            safe_id = "".join(
                c for c in str(raw_user_id)
                if c.isalnum() or c in "_-."
            )

            group_name = ("user_" + safe_id)[:80]

            if not group_name:
                raise ValueError("Invalid user_id")

            await self.channel_layer.group_send(
                group_name,
                {
                    "type": "send_data",
                    "data": {
                        "event": "NEW_DATA",
                        "data": data
                    }
                }
            )

        except Exception as e:
            await self.send(text_data=json.dumps({
                "error": str(e)
            }))