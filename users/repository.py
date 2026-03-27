from config.mongo import db

class UserRepository:

    @staticmethod
    def create_user(data):
        return db.users.insert_one(data)

    @staticmethod
    def get_user(user_id):
        return db.users.find_one({"user_id": user_id})

    @staticmethod
    def update_user(user_id, data):
        return db.users.update_one(
            {"user_id": user_id},
            {"$set": data}
        )

    @staticmethod
    def user_exists(user_id):
        return db.users.find_one({"user_id": user_id}) is not None