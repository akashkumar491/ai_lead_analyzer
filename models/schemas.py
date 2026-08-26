from enum import Enum
from pydantic import BaseModel, Field


class LeadInput(BaseModel):
    company: str
    website: str
    service: str
    budget: str
    goal: str


class Qualification(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"


class QualificationResult(BaseModel):
    qualification: Qualification
    reasoning: str
    missing_information: list[str]
    next_best_action: str
