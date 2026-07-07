from backend.models.requirement import Requirement
from backend.models.test_case import TestCase, TestType


class CoverageMatrix:
    """Maps requirements to test cases and computes coverage by type."""

    def build(self, requirement: Requirement, test_cases: list[TestCase]) -> dict:
        types_present = {tc.test_type for tc in test_cases}
        all_types = set(TestType)
        return {
            "requirement_id": requirement.id,
            "requirement_title": requirement.title,
            "total_tests": len(test_cases),
            "coverage_by_type": {
                t.value: t in types_present for t in all_types
            },
            "coverage_percentage": round(len(types_present) / len(all_types) * 100, 1),
            "matrix": [
                {
                    "test_id": tc.id,
                    "test_title": tc.title,
                    "test_type": tc.test_type.value,
                    "risk_score": tc.risk_score,
                }
                for tc in test_cases
            ],
        }
