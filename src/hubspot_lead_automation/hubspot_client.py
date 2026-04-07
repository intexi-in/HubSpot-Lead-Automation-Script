from __future__ import annotations

import logging
from datetime import datetime, timedelta, timezone
from typing import Any

import requests

logger = logging.getLogger(__name__)


class HubSpotClient:
    def __init__(self, access_token: str, api_version: str = "2026-03") -> None:
        self.base_url = f"https://api.hubapi.com/crm/objects/{api_version}"
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Authorization": f"Bearer {access_token}",
                "Content-Type": "application/json",
            }
        )

    def search_recent_contacts(self, properties: list[str], lookback_minutes: int, limit: int) -> list[dict[str, Any]]:
        since = datetime.now(timezone.utc) - timedelta(minutes=lookback_minutes)
        since_iso = since.isoformat(timespec="milliseconds").replace("+00:00", "Z")

        payload = {
            "filterGroups": [
                {
                    "filters": [
                        {
                            "propertyName": "lastmodifieddate",
                            "operator": "GTE",
                            "value": since_iso,
                        }
                    ]
                }
            ],
            "properties": properties,
            "limit": limit,
            "sorts": [{"propertyName": "lastmodifieddate", "direction": "DESCENDING"}],
        }

        url = f"{self.base_url}/contacts/search"
        response = self.session.post(url, json=payload, timeout=30)
        response.raise_for_status()
        data = response.json()
        results = data.get("results", [])
        logger.info("Fetched %s recent contact(s) from HubSpot.", len(results))
        return results

    def update_contact(self, contact_id: str, properties: dict[str, str]) -> dict[str, Any]:
        url = f"{self.base_url}/contacts/{contact_id}"
        payload = {"properties": properties}
        response = self.session.patch(url, json=payload, timeout=30)
        response.raise_for_status()
        logger.info("Updated HubSpot contact %s.", contact_id)
        return response.json()
