# FastAPI Blog API
A production-style backend blog API built with FastAPI, PostgreSQL, JWT authentication, and SQLAlchemy.

## Features

- JWT Authentication
- Password Hashing
- Blog CRUD Operations
- Authorization & Ownership Validation
- Pagination & Search
- Service Layer Architecture
- Global Exception Handling
- Middleware Logging
- PostgreSQL Integration
- Swagger API Documentation


## Tech Stack

- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- JWT Authentication
- Passlib
- Python


## Project Structure

```
app/
├── routers/
├── services/
├── models.py
├── schemas.py
├── oauth2.py
├── database.py
└── main.py
```


## Installation

```bash
git clone <repo-url>
cd fastapi-blog-api
pip install -r requirements.txt
```


## Environment Variables

Create `.env`

```env
DATABASE_URL=...
SECRET_KEY=...
```


## Run Server

```bash
uvicorn app.main:app --reload
```


## API Documentation

Swagger Docs:
http://127.0.0.1:8000/docs


## Future Improvements

- Docker support
- Alembic migrations
- Automated testing
- CI/CD integration