from pydantic import BaseModel


class Personagem(BaseModel):
    nome: str
    tipo: str
    habilidade: str
    tier: int