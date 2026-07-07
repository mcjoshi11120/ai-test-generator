from backend.models.test_case import TestCase, TestType


class RiskScorer:
  """Simple heuristic risk model. Can be replaced with ML or LLM-based scoring."""

  TYPE_WEIGHTS = {
      TestType.POSITIVE: 1.0,
      TestType.NEGATIVE: 1.2,
      TestType.BOUNDARY: 1.3,
      TestType.SECURITY: 1.5,
      TestType.ACCESSIBILITY: 1.1,
  }

  def score(self, test_case: TestCase, requirement_priority: str = "medium") -> float:
      priority_boost = {"low": 0.0, "medium": 1.0, "high": 2.0, "critical": 3.0}
      base = test_case.risk_score
      type_factor = self.TYPE_WEIGHTS.get(test_case.test_type, 1.0)
      priority_factor = priority_boost.get(requirement_priority.lower(), 1.0)
      return min(10.0, round(base * type_factor + priority_factor * 0.5, 2))

  def rank(self, test_cases: list[TestCase], requirement_priority: str = "medium") -> list[TestCase]:
      return sorted(
          test_cases,
          key=lambda tc: self.score(tc, requirement_priority),
          reverse=True,
      )
