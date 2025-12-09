from pydantic import BaseModel, Field

# Request body for scoring
class ScoreRequest(BaseModel):
    amount: float = Field(gt=0, description="Transaction amount must be greater than 0")

# Response body for scoring
class ScoreResponse(BaseModel):
    risk_score: float
