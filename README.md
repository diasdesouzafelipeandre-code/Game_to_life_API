# FastAPI Study Project

Este repositório é um estudo de desenvolvimento de API usando **FastAPI** em conjunto com **SQLAlchemy** e **AsyncSession**.

O objetivo deste projeto é aprender como construir uma API assíncrona com:

- FastAPI para criação de rotas e validação de dados
- SQLAlchemy ORM para modelagem de banco de dados
- AsyncSession para operações assíncronas no banco
- SQLite como storage local de testes

## Funcionalidades

A API inclui endpoints para:

- criar e listar usuários
- criar e listar categorias
- criar e listar atividades
- criar e listar logs de XP
- criar e listar saldos de XP
- criar e listar atividades de usuários
- criar e listar streaks
- criar e listar dificuldades

## Estrutura do projeto

- `main.py`: inicializa o servidor FastAPI com Uvicorn
- `app/app.py`: implementa os endpoints da API
- `app/db.py`: define os modelos SQLAlchemy e a sessão assíncrona
- `app/schemas.py`: define os schemas Pydantic para validação
- `populate_db.py`: script auxiliar para inserir dados base no banco
- `test.db`: banco SQLite gerado localmente

## Como usar

1. Ative seu ambiente virtual:

```powershell
& .\.venv\Scripts\Activate.ps1
```

2. Execute a aplicação:

```powershell
e:/Programas/Game/.venv/Scripts/python.exe main.py
```

3. Acesse a documentação interativa:

- `http://localhost:8000/docs`

## Observação

Este projeto foi desenvolvido como estudo da ferramenta **FastAPI** com **AsyncSession** e **SQLAlchemy**. A intenção é utilizar esta API em um projeto futuro, aproveitando a base criada aqui para expandir funcionalidades e integrar com outras partes do sistema.

## Endpoints principais

- `POST /user`
- `POST /categories`
- `POST /activities`
- `POST /xplog`
- `POST /xpbalance`
- `POST /user_activity`
- `POST /difficulty`
- `POST /streaks`
- `GET /users`
- `GET /categories`
- `GET /activities`
- `GET /xplog`
- `GET /xpbalance`
- `GET /user_activity`
- `GET /difficulty`
- `GET /streaks`

## Observações finais

Este projeto é um exemplo prático de backend assíncrono em Python e serve como base para futuros desenvolvimentos.
