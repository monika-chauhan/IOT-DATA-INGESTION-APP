import jwt
from urllib.parse import parse_qs
from django.conf import settings
from channels.middleware import BaseMiddleware
from django.contrib.auth.models import AnonymousUser
from asgiref.sync import sync_to_async
from django.contrib.auth import get_user_model

User = get_user_model()


class JWTAuthMiddleware(BaseMiddleware):

    async def __call__(self, scope, receive, send):
        try:
            query_params = parse_qs(scope["query_string"].decode())
            token = query_params.get("token", [None])[0]

            if not token:
                scope["user"] = AnonymousUser()
                return await super().__call__(scope, receive, send)

            decoded = jwt.decode(
                token,
                settings.SECRET_KEY,
                algorithms=["HS256"]
            )

            user_id = decoded.get("user_id")

            user = await sync_to_async(User.objects.get)(id=user_id)
            scope["user"] = user

        except jwt.ExpiredSignatureError:
            print("Token expired")
            scope["user"] = AnonymousUser()

        except Exception as e:
            print("JWT Error:", str(e))
            scope["user"] = AnonymousUser()

        return await super().__call__(scope, receive, send)