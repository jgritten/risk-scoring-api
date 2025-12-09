from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.orm_models.scoring_history import ScoringHistory

def save_score(db: Session, amount: float, risk_score: float):
    try:
        record = ScoringHistory(
            amount=amount,
            risk_score=risk_score
        )
        db.add(record)
        db.commit()
        db.refresh(record)
        return record
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {str(e)}"
        )
