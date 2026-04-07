from __future__ import annotations

import json
import logging
from typing import Any

from openai import OpenAI

logger = logging.getLogger(__name__)


class AIEnricher:
    def __init__(self, api_key: str, model: str) -> None:
        self.client = OpenAI(api_key=api_key)
        self.model = model

    def enrich_contact(self, contact: dict[str, Any]) -> dict[str, str]:
        properties = contact.get("properties", {})
        prompt = {
            "contact": {
                "email": properties.get("email", ""),
                "firstname": properties.get("firstname", ""),
                "lastname": properties.get("lastname", ""),
                "company": properties.get("company", ""),
                "website": properties.get("website", ""),
                "jobtitle": properties.get("jobtitle", ""),
                "latest_source": properties.get("hs_latest_source", ""),
                "hubspotscore": properties.get("hubspotscore", ""),
            }
        }

        instructions = (
            "You are helping a B2B marketing team triage inbound leads. "
            "Return strict JSON only with these keys: summary, industry, intent. "
            "summary must be one sentence under 180 characters. "
            "industry must be a short label. "
            "intent must be exactly one of: High, Medium, Low. "
            "Use only the provided contact data. If data is limited, be conservative."
        )

        response = self.client.responses.create(
            model=self.model,
            instructions=instructions,
            input=json.dumps(prompt),
        )

        raw_text = response.output_text.strip()
        logger.debug("OpenAI raw response for contact %s: %s", contact.get("id"), raw_text)
        parsed = json.loads(raw_text)

        return {
            "summary": str(parsed.get("summary", "")).strip(),
            "industry": str(parsed.get("industry", "Unknown")).strip(),
            "intent": self._normalize_intent(str(parsed.get("intent", "Low")).strip()),
        }

    @staticmethod
    def _normalize_intent(intent: str) -> str:
        normalized = intent.capitalize()
        if normalized not in {"High", "Medium", "Low"}:
            return "Low"
        return normalized
