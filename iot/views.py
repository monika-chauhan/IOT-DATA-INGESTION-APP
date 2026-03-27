from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .serializers import IoTDataSerializer
from .services import IoTService


class IoTDataIngestView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = IoTDataSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=400)

        try:
            result = IoTService.ingest_data(serializer.validated_data)
            return Response(result, status=201)
        except ValueError as e:
            return Response({"error": str(e)}, status=400)
        

class LatestIoTDataView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, user_id):
        try:
            data = IoTService.get_latest_data(user_id)
            return Response(data)
        except ValueError as e:
            return Response({"error": str(e)}, status=404)

class HistoryIoTDataView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, user_id):
        limit = int(request.GET.get("limit", 50))

        try:
            data = IoTService.get_history_data(user_id, limit)
            return Response(data)
        except ValueError as e:
            return Response({"error": str(e)}, status=404)