from .repository import UserRepository

class UserService:

    @staticmethod
    def create_user(data):
        if UserRepository.user_exists(data["user_id"]):
            raise ValueError("User already exists")

        UserRepository.create_user(data)
        return data

    @staticmethod
    def get_user(user_id):
        user = UserRepository.get_user(user_id)
        if not user:
            raise ValueError("User not found")
        return user

    @staticmethod
    def update_user(user_id, data):
        user = UserRepository.get_user(user_id)
        if not user:
            raise ValueError("User not found")

        UserRepository.update_user(user_id, data)
        updated_user = {**user, **data}

        if "_id" in updated_user:
            updated_user["_id"] = str(updated_user["_id"])

        return updated_user