from database import collection
from bson import ObjectId


def create_personagem(dados):
    return collection.insert_one(dados).inserted_id


def get_all_personagens():
    return list(collection.find())


def get_personagem_by_id(id):
    return collection.find_one({"_id": ObjectId(id)})


def update_personagem(id, dados):
    return collection.update_one({"_id": ObjectId(id)}, {"$set": dados})


def delete_personagem(id):
    return collection.delete_one({"_id": ObjectId(id)})