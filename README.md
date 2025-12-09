# 📊 Risk Scoring API  
### _A learning project by **Justin Gritten** exploring Python backend development using FastAPI, SQLAlchemy, PostgreSQL, and Alembic._

---

## 🚀 Overview

This project represents my personal upskilling journey into **Python backend development**.  
Although my professional background is primarily in **.NET, Node.js, and React**, my goal here is to gain hands-on experience building a production-quality API using modern Python tooling.

To do this, I’m building a simplified **risk scoring service** that demonstrates:

- FastAPI for high-performance API endpoints  
- SQLAlchemy (2.0 style) for ORM/database modeling  
- Alembic for schema migrations  
- PostgreSQL for persistent storage  
- A clean service/repository architectural structure  

This repo showcases both my learning process and my commitment to expanding my backend engineering skill set.

---

## 🧠 Why I’m Building This

As I pursue roles where Python is increasingly important, I wanted a project that proves:

- I’m actively learning the ecosystem  
- I can build real backend services with Python  
- I understand modern patterns around ORMs, migrations, and API design  
- I can apply production-style architecture, not just toy scripts  

This project is intentionally structured to resemble a real-world backend service rather than a tutorial.

---

## 🏗 Tech Stack

| Area | Technology |
|------|------------|
| API Framework | **FastAPI** |
| ORM | **SQLAlchemy 2.0** |
| Database | **PostgreSQL** |
| Migrations | **Alembic** |
| Validation | **Pydantic** |
| Web Server | **Uvicorn** |

---

## 📁 Project Structure

```
app/
 ├── api/               # Route handlers (FastAPI endpoints)
 ├── services/          # Business logic layer
 ├── repositories/      # Database interaction layer
 ├── orm_models/        # SQLAlchemy ORM models
 ├── database/          # DB engine + session management
 └── main.py            # FastAPI application entry point

alembic/
 ├── versions/          # Auto-generated migration files
 └── env.py             # Alembic environment configuration
```

This structure keeps responsibilities separated and scalable — the same architecture used in professional backend applications.

---

## 🔧 Setup Instructions

### 1. Install Python dependencies

```
pip install -r requirements.txt
```

### 2. Create your `.env` file  
Base it on `.env.example`:

```
DATABASE_URL=postgresql+psycopg2://postgres:YOURPASSWORD@localhost:5432/risk_scoring
```

### 3. Apply database migrations

```
alembic upgrade head
```

### 4. Start the API server

```
uvicorn app.main:app --reload
```

Then open:

👉 **Swagger UI**: http://127.0.0.1:8000/docs  
👉 **Redoc**: http://127.0.0.1:8000/redoc  

---

## 🧪 Example Endpoint

### POST `/scoring`

**Request:**

```json
{
  "amount": 500
}
```

**Response:**

```json
{
  "risk_score": 0.25
}
```

Records are saved in PostgreSQL via SQLAlchemy, with changes tracked through Alembic migrations.

---

## 🎯 Goals of This Project

- Build comfort using FastAPI for backend development  
- Learn SQLAlchemy’s ORM and session handling  
- Practice schema versioning using Alembic  
- Understand PostgreSQL workflows from a Python backend  
- Structure code using service + repository layers  
- Prepare myself for Python-oriented roles  

---

## 🙋‍♂️ About Me

I’m **Justin Gritten**, a full-stack engineer and development manager currently expanding my experience into Python backend development.

This project is a reflection of my commitment to continuous learning and the desire to build systems using the best tools available — even outside my primary tech stack.

---

## 🤝 Feedback Welcome

Since this is a learning project, feedback, suggestions, and pull requests are absolutely welcome.  
If something could be structured better, let me know — that’s the point of this project.

---

# 🎉 Thanks for taking a look!
