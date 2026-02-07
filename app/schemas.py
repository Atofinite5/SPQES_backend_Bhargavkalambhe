from pydantic import BaseModel, Field, field_validator
from enum import Enum
from typing import Dict, Optional

class SkillLevel(str, Enum):
    JUNIOR = "Junior"
    INTERMEDIATE = "Intermediate"
    ADVANCED = "Advanced"
    EXPERT = "Expert"

class EvaluationInput(BaseModel):
    provider_id: str = Field(..., description="Unique identifier for the service provider")
    years_of_experience: float = Field(..., ge=0, description="Years of professional experience")
    completed_projects: int = Field(..., ge=0, description="Number of successfully completed projects")
    primary_skill_level: SkillLevel = Field(..., description="Assessed skill level")
    client_rating: float = Field(..., ge=0, le=5.0, description="Average client rating (0.0 to 5.0)")
    profile_completeness: float = Field(..., ge=0, le=100.0, description="Percentage of profile completion")

class ScoreBreakdown(BaseModel):
    experience_score: float
    projects_score: float
    skill_score: float
    rating_score: float
    profile_score: float

class EvaluationResult(BaseModel):
    provider_id: str
    quality_score: float
    quality_category: str
    breakdown: ScoreBreakdown
