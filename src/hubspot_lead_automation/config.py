from __future__ import annotations

import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


def _bool(name: str, default: bool) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}


def _csv(name: str, default: str) -> list[str]:
    value = os.getenv(name, default)
    return [item.strip() for item in value.split(",") if item.strip()]


@dataclass(frozen=True)
class Settings:
    hubspot_access_token: str
    openai_api_key: str
    openai_model: str
    hubspot_api_version: str
    lookback_minutes: int
    max_contacts: int
    dry_run: bool
    log_level: str
    read_properties: list[str]
    prop_ai_summary: str
    prop_ai_industry: str
    prop_ai_intent: str
    prop_ai_last_processed: str



def load_settings() -> Settings:
    hubspot_access_token = os.getenv("HUBSPOT_ACCESS_TOKEN", "").strip()
    openai_api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not hubspot_access_token:
        raise ValueError("Missing HUBSPOT_ACCESS_TOKEN in environment.")
    if not openai_api_key:
        raise ValueError("Missing OPENAI_API_KEY in environment.")

    return Settings(
        hubspot_access_token=hubspot_access_token,
        openai_api_key=openai_api_key,
        openai_model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini").strip(),
        hubspot_api_version=os.getenv("HUBSPOT_API_VERSION", "2026-03").strip(),
        lookback_minutes=int(os.getenv("LOOKBACK_MINUTES", "1440")),
        max_contacts=int(os.getenv("MAX_CONTACTS", "25")),
        dry_run=_bool("DRY_RUN", True),
        log_level=os.getenv("LOG_LEVEL", "INFO").strip().upper(),
        read_properties=_csv(
            "HUBSPOT_READ_PROPERTIES",
            "email,firstname,lastname,company,website,jobtitle,hs_latest_source,createdate,hubspotscore",
        ),
        prop_ai_summary=os.getenv("HUBSPOT_PROP_AI_SUMMARY", "lead_ai_summary").strip(),
        prop_ai_industry=os.getenv("HUBSPOT_PROP_AI_INDUSTRY", "lead_ai_industry").strip(),
        prop_ai_intent=os.getenv("HUBSPOT_PROP_AI_INTENT", "lead_ai_intent").strip(),
        prop_ai_last_processed=os.getenv("HUBSPOT_PROP_AI_LAST_PROCESSED", "lead_ai_last_processed").strip(),
    )
