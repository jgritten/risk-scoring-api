from fastapi import FastAPI
from app.api import scoring
from app.database.connection import engine
from app.database.base import Base

from app.orm_models import scoring_history

# Create the FastAPI application instance.
# This is the core object responsible for routing, dependency injection,
# middleware, startup events, and anything else the service will do.
app = FastAPI()

# Create all tables in the database
# Base.metadata.create_all(bind=engine)

# Register the router paths
app.include_router(scoring.router, prefix="/scoring")

# Define a very simple GET endpoint for testing.
@app.get("/")
def read_root():
    return {"message": "Risk Scoring API is running"}
