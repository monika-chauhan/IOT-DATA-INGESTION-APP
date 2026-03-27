from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .serializers import UserSerializer, UpdateUserSerializer
from .services import UserService


class UserCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = UserSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=400)

        try:
            user = UserService.create_user(serializer.validated_data)
            return Response(user, status=201)
        except ValueError as e:
            return Response({"error": str(e)}, status=400)


class UserDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, user_id):
        try:
            user = UserService.get_user(user_id)
            user["_id"] = str(user["_id"])  # convert ObjectId
            return Response(user)
        except ValueError as e:
            return Response({"error": str(e)}, status=404)

    def put(self, request, user_id):
        serializer = UpdateUserSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=400)

        try:
            user = UserService.update_user(user_id, serializer.validated_data)
            return Response(user)
        except ValueError as e:
            return Response({"error": str(e)}, status=404)