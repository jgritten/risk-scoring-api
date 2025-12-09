from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database.base import Base
from dotenv import load_dotenv
import os

load_dotenv()

# SQLite connection string
# DATABASE_URL = "sqlite:///./risk_scoring.db"
# PostgreSQL connection string
DATABASE_URL = os.getenv("DATABASE_URL")


# Create the database engine
engine = create_engine(
    DATABASE_URL,
    # connect_args={"check_same_thread": False}  # Required only for SQLite
)

# Session factory for interacting with the DB
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
