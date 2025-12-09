from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.repositories.scoring_repository import save_score

def score_transaction(db: Session, amount: float) -> float:
    if amount > 1_000_000:
        raise HTTPException(status_code=400, detail="Amount exceeds maximum supported transaction size")

    risk = 0.8 if amount > 1000 else 0.1
    save_score(db, amount, risk)
    return risk
