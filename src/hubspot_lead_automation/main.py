from __future__ import annotations

import logging
from datetime import datetime, timezone

from hubspot_lead_automation.ai_enrichment import AIEnricher
from hubspot_lead_automation.config import load_settings
from hubspot_lead_automation.hubspot_client import HubSpotClient
from hubspot_lead_automation.logging_utils import setup_logging

logger = logging.getLogger(__name__)


def run() -> None:
    settings = load_settings()
    setup_logging(settings.log_level)

    hubspot = HubSpotClient(
        access_token=settings.hubspot_access_token,
        api_version=settings.hubspot_api_version,
    )
    enricher = AIEnricher(api_key=settings.openai_api_key, model=settings.openai_model)

    contacts = hubspot.search_recent_contacts(
        properties=settings.read_properties,
        lookback_minutes=settings.lookback_minutes,
        limit=settings.max_contacts,
    )

    if not contacts:
        logger.info("No recent contacts found. Exiting.")
        return

    processed_at = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")

    for contact in contacts:
        contact_id = contact.get("id")
        email = contact.get("properties", {}).get("email", "")
        logger.info("Processing contact %s (%s)", contact_id, email)

        try:
            enrichment = enricher.enrich_contact(contact)
        except Exception as exc:  # noqa: BLE001
            logger.exception("AI enrichment failed for contact %s: %s", contact_id, exc)
            continue

        update_payload = {
            settings.prop_ai_summary: enrichment["summary"],
            settings.prop_ai_industry: enrichment["industry"],
            settings.prop_ai_intent: enrichment["intent"],
            settings.prop_ai_last_processed: processed_at,
        }

        if settings.dry_run:
            logger.info("DRY_RUN enabled. Would update %s with %s", contact_id, update_payload)
            continue

        try:
            hubspot.update_contact(contact_id=contact_id, properties=update_payload)
        except Exception as exc:  # noqa: BLE001
            logger.exception("HubSpot update failed for contact %s: %s", contact_id, exc)


if __name__ == "__main__":
    run()
