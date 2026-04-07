# 👾 Characters API (CRUD)

API RESTful para gerenciamento de personagens, desenvolvida com foco em alta performance e organização modular.

## 🛠️ Tecnologias

- **Linguagem:** Python 3.14.3
- **Framework:** FastAPI
- **Banco de Dados:** MongoDB (NoSQL)
- **Containerização:** Docker & Docker Compose

## 🏗️ Arquitetura Modular

O projeto segue uma estrutura de camadas para garantir a manutenibilidade:

- `schemas/`: Schemas de dados e validações com Pydantic.
- `repositories/`: Camada de persistência e comunicação com MongoDB.
- `services/`: Lógica de negócio e tratamento de exceções.
- `routers/`: Definição de rotas e exposição dos endpoints.

## 🚀 Como Executar

1. Certifique-se de que o Docker Desktop está rodando.
2. No terminal da pasta raiz, execute:
   ```bash
   docker-compose up --build -d
   ```