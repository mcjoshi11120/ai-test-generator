# AI Test Case Generator

Turn PRDs, Jira stories, and requirements into **structured test suites** with coverage matrices and risk scoring.

## Problem

QA/SDET teams spend significant time manually reading requirements and designing test cases:
- Positive / happy-path scenarios
- Negative, edge, and boundary cases
- Security and accessibility coverage
- Requirement-to-test traceability
- Risk-based prioritization

This project is an **AI assistant** that automates test design and produces exportable artifacts.

## Features

- Upload requirement documents (text, PDF, Word, Jira export)
- Generate positive, negative, boundary, security, and accessibility tests
- Produce requirement coverage matrix
- Risk score per scenario
- Export to Excel/CSV for Jira or TestRail import
- Streamlit UI to review, edit, and approve generated tests

## Tech stack

- **Backend**: Python, FastAPI
- **LLM**: Pluggable client (OpenAI, Anthropic, etc.)
- **Frontend**: Streamlit
- **Export**: pandas + openpyxl

## Project structure

```
ai-test-generator/
├── backend/
│   ├── app.py
│   ├── models/
│   ├── services/
│   └── api/
├── frontend/
│   └── streamlit_app.py
├── docs/
├── tests/
└── docker/
```

## Quick start

```bash
cd ai-test-generator
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export OPENAI_API_KEY=your-key-here
uvicorn backend.app:app --reload --port 8000
# In another terminal:
streamlit run frontend/streamlit_app.py
```

API docs: http://localhost:8000/docs

## Interview story

> "I built an AI assistant that reduced manual test design effort by converting requirements directly into structured test suites with risk scoring and a coverage matrix."
