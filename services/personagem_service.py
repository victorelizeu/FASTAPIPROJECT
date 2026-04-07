from repositories.personagem_repository import *
from bson.errors import InvalidId
from bson import ObjectId


def format_personagem(personagem):
    personagem["_id"] = str(personagem["_id"])
    return personagem


def create_personagem_service(personagem):
    result = create_personagem(personagem.model_dump())

    return {"mensagem": "Personagem criado!", "_id": str(result)}


def get_all_personagens_service():
    lista = get_all_personagens()

    return [format_personagem(item) for item in lista]


def get_personagem_by_id_service(id):
    try:
        persona = get_personagem_by_id(id)

        if persona:
            return format_personagem(persona)
        elif persona == None:
            return {"erro": "não encontrado!"}
    except InvalidId:
        return {"erro": "id invalido!"}


def update_personagem_service(id, personagem):
    try:
        resultado = update_personagem(id, personagem.model_dump())

        if resultado.matched_count == 0:
            return {"erro": "Não existe personagem com esse ID no banco!"}
        else:
            return {"msg": "Personagem atualizado!"}
    except InvalidId:
        return {"erro": "ID inválido!"}


def delete_personagem_service(id):
    try:
        resultado = delete_personagem(id)

        if resultado.deleted_count == 0:
            return {"erro": "personagem não encontrado!"}
        else:
            return {"msg": "Personagem deletado!"}
    except InvalidId:
        return {"erro": "ID Inválido!"}