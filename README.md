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

1. **Configuração**: Certifique-se de que o Docker Desktop está instalado e rodando em sua máquina.
2. **Download**: Clone este repositório ou baixe os arquivos em uma pasta.
3. **Execução**: Abra o terminal dentro da pasta do projeto e execute o comando:
   `docker-compose up --build -d`
4. **Acesso**: Após o Docker finalizar, a API estará ativa. Acesse a documentação automática em: `http://localhost:8000/docs`
5. **Testes**: No link acima, você pode testar todos os endpoints clicando em "Try it out".
6. **Encerramento**: Para parar os servidores e liberar a memória do PC, use o comando:
   `docker-compose down`

## 📡 Endpoints da API

Abaixo estão as rotas disponíveis descritas em formato de texto:

- **POST /chars**
  Cria um novo personagem. Você deve enviar no corpo da requisição o Nome, Tipo, Habilidade e Tier.
- **GET /chars**
  Retorna a lista de todos os personagens cadastrados no banco de dados.

- **GET /chars/{id}**
  Busca e retorna as informações detalhadas de apenas um personagem, utilizando o seu ID único.

- **PUT /chars/{id}**
  Atualiza os dados de um personagem já existente. É necessário passar o ID na URL e os novos dados no corpo.

- **DELETE /chars/{id}**
  Remove permanentemente um personagem do banco de dados através do seu ID.