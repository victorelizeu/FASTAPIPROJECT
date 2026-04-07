from fastapi import FastAPI
from routers.personagem_router import *

app = FastAPI()

app.include_router(router)


@app.get("/")
def home():
    return {"MSG": "API de Personagens rodando!"}