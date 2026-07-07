from enum import Enum
from pydantic import BaseModel, Field


class TestType(str, Enum):
    POSITIVE = "positive"
    NEGATIVE = "negative"
    BOUNDARY = "boundary"
    SECURITY = "security"
    ACCESSIBILITY = "accessibility"


class TestCase(BaseModel):
    id: str
    requirement_id: str
    title: str
    steps: list[str]
    expected_result: str
    test_type: TestType
    risk_score: float = Field(ge=0.0, le=10.0)
    tags: list[str] = []


class TestSuite(BaseModel):
    requirement_id: str
    test_cases: list[TestCase]
    coverage_percentage: float = 0.0
