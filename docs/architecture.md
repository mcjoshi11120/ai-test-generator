# Architecture

## Flow

1. User uploads requirement text via Streamlit or REST API
2. `TestGenerator` calls `LLMClient` with structured prompt
3. LLM returns JSON test cases (positive, negative, boundary, security, accessibility)
4. `RiskScorer` ranks tests by type and priority
5. `CoverageMatrix` maps requirements to tests
6. User exports to Excel via `/api/v1/export/excel`

## Components

| Module | Responsibility |
|--------|----------------|
| `llm_client.py` | Pluggable LLM API with mock fallback |
| `test_generator.py` | Requirement → TestSuite |
| `risk_scoring.py` | Heuristic risk ranking |
| `coverage_matrix.py` | Requirement traceability |
