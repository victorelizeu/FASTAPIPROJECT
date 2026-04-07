from pymongo import MongoClient
import os

MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27018")

cliente = MongoClient(MONGO_URL)

banco = cliente["banco_jones"]

collection = banco["chars"]