# AutoMax

Sistema de terminal para a concessionária AutoMax, feito em Python com banco PostgreSQL.
Cada usuário cria sua conta, faz login e gerencia os próprios veículos.

## Integrantes

- João Felipe
- Mickael Henrique

## Funcionalidades

- Cadastro e login de usuários, com a senha guardada como hash (bcrypt)
- Cadastro, listagem, busca por marca ou modelo, atualização e exclusão de veículos
- Cada usuário só vê e altera os veículos que ele mesmo cadastrou

## Estrutura

```
├── main.py              # inicia o programa
├── banco/               # tudo que fala com o banco de dados
│   ├── conexao.py
│   ├── usuarios.py
│   ├── catalogo.py
│   └── veiculos.py
├── telas/               # tudo que fala com o usuário
│   ├── usuarios.py
│   └── veiculos.py
├── sql/schema.sql       # criação das tabelas e dados iniciais
└── requirements.txt
```

## Como rodar

1. Subir o PostgreSQL (com Docker):

   ```bash
   docker run -d --name prova03-postgres -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=automax -p 5433:5432 postgres:17-alpine
   ```

2. Criar as tabelas:

   ```bash
   docker exec -i prova03-postgres psql -U postgres -d automax < sql/schema.sql
   ```

3. Instalar as dependências e rodar:

   ```bash
   python3 -m venv .venv
   .venv/bin/pip install -r requirements.txt
   .venv/bin/python main.py
   ```

   No Windows, use `.venv\Scripts\pip` e `.venv\Scripts\python`.
