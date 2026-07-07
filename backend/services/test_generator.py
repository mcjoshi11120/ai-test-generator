import uuid

from backend.models.requirement import Requirement
from backend.models.test_case import TestCase, TestSuite, TestType
from backend.services.llm_client import LLMClient

SYSTEM_PROMPT = """You are a senior QA engineer. Given a requirement, generate structured test cases.
Return JSON with key "test_cases" — a list of objects with:
title, steps (list), expected_result, test_type (positive|negative|boundary|security|accessibility),
risk_score (0-10), tags (list).
Generate at least one of each test type when applicable."""


class TestGenerator:
    def __init__(self, llm_client: LLMClient | None = None):
        self.llm = llm_client or LLMClient()

    def generate(self, requirement: Requirement) -> TestSuite:
        user_prompt = f"Requirement ID: {requirement.id}\nTitle: {requirement.title}\n\n{requirement.description}"
        data = self.llm.complete_json(SYSTEM_PROMPT, user_prompt)
        test_cases = []
        for idx, item in enumerate(data.get("test_cases", []), start=1):
            test_cases.append(TestCase(
                id=f"TC-{requirement.id}-{idx}",
                requirement_id=requirement.id,
                title=item.get("title", f"Test case {idx}"),
                steps=item.get("steps", []),
                expected_result=item.get("expected_result", ""),
                test_type=TestType(item.get("test_type", "positive")),
                risk_score=float(item.get("risk_score", 5.0)),
                tags=item.get("tags", []),
            ))
        return TestSuite(
            requirement_id=requirement.id,
            test_cases=test_cases,
            coverage_percentage=100.0 if test_cases else 0.0,
        )

    def generate_from_text(self, text: str, title: str = "Untitled") -> TestSuite:
        requirement = Requirement(
            id=str(uuid.uuid4())[:8],
            title=title,
            description=text,
        )
        return self.generate(requirement)
