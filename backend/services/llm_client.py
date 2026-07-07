import json
import os
from typing import Any

import httpx


class LLMClient:
    """Pluggable LLM client. Defaults to OpenAI-compatible API."""

    def __init__(self, api_key: str | None = None, model: str = "gpt-4o-mini"):
        self.api_key = api_key or os.environ.get("OPENAI_API_KEY", "")
        self.model = model
        self.base_url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")

    def complete(self, system_prompt: str, user_prompt: str) -> str:
        if not self.api_key or os.environ.get("USE_MOCK_LLM") == "true":
            return self._mock_response(user_prompt)

        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": 0.2,
        }
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        with httpx.Client(timeout=60.0) as client:
            response = client.post(f"{self.base_url}/chat/completions", json=payload, headers=headers)
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]

    def complete_json(self, system_prompt: str, user_prompt: str) -> dict[str, Any]:
        raw = self.complete(system_prompt, user_prompt)
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            start = raw.find("{")
            end = raw.rfind("}") + 1
            if start >= 0 and end > start:
                return json.loads(raw[start:end])
            raise

    def _mock_response(self, user_prompt: str) -> str:
        """Fallback when no API key is set — useful for local dev/demo."""
        return json.dumps({
            "test_cases": [
                {
                    "title": "Verify happy path for submitted requirement",
                    "steps": ["Given the requirement context", "When the feature is exercised", "Then expected behavior occurs"],
                    "expected_result": "Feature behaves as described in requirement",
                    "test_type": "positive",
                    "risk_score": 7.5,
                    "tags": ["smoke", "mock"],
                }
            ]
        })
