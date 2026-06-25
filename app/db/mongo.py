# from pymongo import MongoClient
# import os

# MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")

# client = MongoClient(MONGO_URL)

# db = client["finansu_ai"]   

from pymongo import MongoClient
import os

MONGO_URL = os.getenv("MONGO_URL", "mongodb://mongo:mongo123@localhost:27017/")

client = MongoClient(MONGO_URL)
db = client["finansu_ai"]