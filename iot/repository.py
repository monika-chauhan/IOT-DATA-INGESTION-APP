from config.mongo import db

class IoTRepository:

    @staticmethod
    def insert_data(data):
        return db.iot_data.insert_one(data)

    @staticmethod
    def get_latest(user_id):
        return db.iot_data.find_one(
            {"user_id": user_id},
            sort=[("timestamp", -1)]
        )

    @staticmethod
    def get_history(user_id, limit=50):
        return list(
            db.iot_data.find({"user_id": user_id})
            .sort("timestamp", -1)
            .limit(limit)
        )