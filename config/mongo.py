from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from config.contants import MONGO_URI

uri = MONGO_URI

# Create client
client = MongoClient(uri, server_api=ServerApi('1'))

# ALWAYS define db globally
db = client["iot_db"]

# Optional: Test connection
try:
    client.admin.command('ping')
    print(" MongoDB connected successfully")
except Exception as e:
    print("MongoDB connection error:", e)

