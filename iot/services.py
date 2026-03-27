from users.repository import UserRepository
from .repository import IoTRepository

class IoTService:

    @staticmethod
    def ingest_data(data):
        user = UserRepository.get_user(data["user_id"])

        if not user:
            raise ValueError("User does not exist")

        if user["status"] != "active":
            raise ValueError("User is not active")

        result = IoTRepository.insert_data(data)
        return {
            "message": "Data ingested successfully",
            "id": str(result.inserted_id)   # safe conversion
        }
    @staticmethod
    def get_latest_data(user_id):
        user = UserRepository.get_user(user_id)
        if not user:
            raise ValueError("User not found")

        data = IoTRepository.get_latest(user_id)
        if not data:
            return {}

        data["_id"] = str(data["_id"])
        return data

    @staticmethod
    def get_history_data(user_id, limit):
        user = UserRepository.get_user(user_id)
        if not user:
            raise ValueError("User not found")

        records = IoTRepository.get_history(user_id, limit)

        for r in records:
            r["_id"] = str(r["_id"])

        return records