# FastXWhat

FastXWhat is a long-term learning project for building a clean, professional
FastAPI backend from the ground up.

The goal is not to rush toward a production SaaS. The goal is to learn FastAPI
progressively, with a project structure that stays understandable for beginners
while still reflecting patterns used in real backend applications.

## Folder Structure

```text
fastxwhat/
|-- app/
|   |-- main.py
|   |-- api/
|   |-- core/
|   |-- models/
|   |-- schemas/
|   |-- services/
|   |-- db/
|   |-- dependencies/
|   |-- middleware/
|   `-- utils/
|-- tests/
|-- README.md
|-- ROADMAP.md
|-- pyproject.toml
`-- .gitignore
```

## Tech Stack

- Python 3.12
- FastAPI
- Uvicorn
- uv

## Running the Project

Install dependencies:

```bash
uv sync
```

Start the development server:

```bash
uv run uvicorn app.main:app --reload
```

Open the API in your browser:

- Application: http://127.0.0.1:8000
- Interactive docs: http://127.0.0.1:8000/docs

## Learning Philosophy

FastXWhat grows one concept at a time. Each new FastAPI feature should be added
only when the project is ready for it, and each step should leave the codebase
clearer than before.

## Goals

- Learn FastAPI fundamentals
- Understand production project structure
- Explore authentication, databases, async, middleware, background tasks, WebSockets, and more
- Git & GitHub
