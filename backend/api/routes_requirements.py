import uuid

from fastapi import APIRouter

from backend.models.requirement import Requirement, RequirementInput
from backend.services.coverage_matrix import CoverageMatrix
from backend.services.risk_scoring import RiskScorer
from backend.services.test_generator import TestGenerator

router = APIRouter()
generator = TestGenerator()
scorer = RiskScorer()
matrix_builder = CoverageMatrix()


@router.post("/requirements/generate")
def generate_tests(payload: RequirementInput):
    requirement = Requirement(
        id=str(uuid.uuid4())[:8],
        title=payload.title,
        description=payload.text,
        source=payload.source,
    )
    suite = generator.generate(requirement)
    ranked = scorer.rank(suite.test_cases)
    coverage = matrix_builder.build(requirement, ranked)
    return {
        "requirement": requirement.model_dump(),
        "test_suite": {**suite.model_dump(), "test_cases": [tc.model_dump() for tc in ranked]},
        "coverage_matrix": coverage,
    }
