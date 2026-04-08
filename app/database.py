from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
# Pascal - HelloWorld
# Camel, snake - helloWorld()
# snake
# screaming snake case

client = MongoClient(MONGO_URL)
db = client["Ecomm"]
collection = db["products"]
user_collection = db["users"]