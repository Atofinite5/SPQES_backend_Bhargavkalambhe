from fastapi import FastAPI, HTTPException, status
from app.schemas import EvaluationInput, EvaluationResult
from app.services import EvaluationService
from typing import Dict

app = FastAPI(
    title="Service Provider Quality Evaluation System (SPQES)",
    description="API for assessing service providers based on predefined rules.",
    version="1.0.0"
)

# In-memory storage for demonstration purposes
# In a real system, this would be a database (SQL or NoSQL)
fake_db: Dict[str, EvaluationResult] = {}

service = EvaluationService()

@app.post("/submit", response_model=EvaluationResult, status_code=status.HTTP_201_CREATED)
async def submit_evaluation(data: EvaluationInput):
    """
    Submit provider data for evaluation.
    Calculates quality score, category, and breakdown.
    Stores the result.
    """
    result = service.evaluate_provider(data)
    fake_db[data.provider_id] = result
    return result

@app.get("/fetch/{provider_id}", response_model=EvaluationResult)
async def fetch_evaluation(provider_id: str):
    """
    Fetch a previously submitted evaluation by Provider ID.
    """
    if provider_id not in fake_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Provider with ID '{provider_id}' not found."
        )
    return fake_db[provider_id]

@app.get("/")
async def root():
    return {"message": "Welcome to SPQES API. Use /docs for interactive documentation."}
