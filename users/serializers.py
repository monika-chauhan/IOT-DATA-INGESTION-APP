from rest_framework import serializers

class UserSerializer(serializers.Serializer):
    user_id = serializers.CharField()
    name = serializers.CharField()
    status = serializers.ChoiceField(choices=["active", "inactive"])


class UpdateUserSerializer(serializers.Serializer):
    name = serializers.CharField(required=False)
    status = serializers.ChoiceField(choices=["active", "inactive"], required=False)