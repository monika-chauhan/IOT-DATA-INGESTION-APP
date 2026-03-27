from rest_framework import serializers
import time

class IoTDataSerializer(serializers.Serializer):
    user_id = serializers.CharField()
    metric_1 = serializers.FloatField()
    metric_2 = serializers.FloatField()
    metric_3 = serializers.FloatField()
    timestamp = serializers.IntegerField()

    def validate(self, data):
        if not (0 <= data["metric_1"] <= 100):
            raise serializers.ValidationError("metric_1 must be between 0 and 100")

        if not (0 <= data["metric_2"] <= 200):
            raise serializers.ValidationError("metric_2 must be between 0 and 200")

        if data["timestamp"] > int(time.time()):
            raise serializers.ValidationError("Timestamp cannot be in future")

        return data