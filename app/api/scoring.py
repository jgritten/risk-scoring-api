from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.models.scoring_models import ScoreRequest, ScoreResponse
from app.services.scoring_service import score_transaction
from app.database.connection import get_db

# Create a router object.
# This will hold all endpoints related to "scoring".
router = APIRouter()

# Define a simple GET endpoint for scoring.
@router.post("/", response_model=ScoreResponse)
def calculate_score(
    req: ScoreRequest,
    db: Session = Depends(get_db)
):
    score = score_transaction(db, req.amount)
    return ScoreResponse(risk_score=score)