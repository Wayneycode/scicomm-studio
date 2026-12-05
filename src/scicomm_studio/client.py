"""OpenAI-compatible client for the xAI Grok API."""

from __future__ import annotations

import json
import os
from typing import Any

import httpx

DEFAULT_BASE_URL = "https://api.x.ai/v1"
# Documented default as of https://docs.x.ai/docs/models (Dec 2025/2026 catalogue).
# Override with env XAI_MODEL or --model. Always re-check docs.x.ai before production use.
DEFAULT_MODEL = "grok-4.7"


class XAIError(RuntimeError):
    """Raised when the xAI API returns an error or unusable payload."""


class GrokClient:
    """Thin chat-completions client (OpenAI-compatible)."""

    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str | None = None,
        model: str | None = None,
        timeout: float = 120.0,
    ) -> None:
        self.api_key = api_key if api_key is not None else os.getenv("XAI_API_KEY", "")
        self.base_url = (base_url or os.getenv("XAI_BASE_URL") or DEFAULT_BASE_URL).rstrip(
            "/"
        )
        self.model = model or os.getenv("XAI_MODEL") or DEFAULT_MODEL
        self.timeout = timeout

    def require_api_key(self) -> None:
        if not self.api_key:
            raise XAIError(
                "Missing XAI_API_KEY. Export it or put it in a local .env file "
                "(see .env.example). Get a key at https://console.x.ai"
            )

    def chat_json(
        self,
        *,
        system: str,
        user: str,
        temperature: float = 0.4,
    ) -> dict[str, Any]:
        """Call chat/completions and parse the assistant message as JSON."""
        self.require_api_key()
        payload = {
            "model": self.model,
            "temperature": temperature,
            "response_format": {"type": "json_object"},
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
        }
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        url = f"{self.base_url}/chat/completions"
        try:
            with httpx.Client(timeout=self.timeout) as client:
                resp = client.post(url, headers=headers, json=payload)
        except httpx.HTTPError as exc:
            raise XAIError(f"Network error calling xAI API: {exc}") from exc

        if resp.status_code >= 400:
            raise XAIError(
                f"xAI API HTTP {resp.status_code}: {resp.text[:800]}"
            )

        try:
            data = resp.json()
            content = data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError, ValueError) as exc:
            raise XAIError(f"Unexpected xAI response shape: {resp.text[:800]}") from exc

        return parse_json_object(content)


def parse_json_object(text: str) -> dict[str, Any]:
    """Parse a JSON object from model text; tolerate optional markdown fences."""
    cleaned = text.strip()
    if cleaned.startswith("```"):
        lines = cleaned.splitlines()
        # drop first fence line and optional trailing fence
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        cleaned = "\n".join(lines).strip()
        if cleaned.lower().startswith("json"):
            cleaned = cleaned[4:].lstrip()
    try:
        obj = json.loads(cleaned)
    except json.JSONDecodeError as exc:
        raise XAIError(f"Model did not return valid JSON: {exc}") from exc
    if not isinstance(obj, dict):
        raise XAIError("Model JSON root must be an object")
    return obj
