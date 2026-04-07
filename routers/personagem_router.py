from fastapi import APIRouter
from services.personagem_service import *
from schemas.personagem_schema import Personagem

router = APIRouter()


@router.post("/chars")
def post(personagem: Personagem):
    return create_personagem_service(personagem)


@router.get("/chars")
def get():
    return get_all_personagens_service()


@router.get("/chars/{id}")
def get_by_id(id: str):
    return get_personagem_by_id_service(id)


@router.put("/chars/{id}")
def update(id: str, personagem: Personagem):
    return update_personagem_service(id, personagem)


@router.delete("/chars/{id}")
def delete(id: str):
    return delete_personagem_service(id)