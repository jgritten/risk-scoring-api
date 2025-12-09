from sqlalchemy import Column, Integer, Float, DateTime, func
from app.database.base import Base

class ScoringHistory(Base):
    __tablename__ = "scoring_history"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float, nullable=False)
    risk_score = Column(Float, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
