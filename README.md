# HubSpot Lead Automation

A small Python project you can upload to GitHub to show practical experience with HubSpot, inbound leads, workflows, and AI-assisted automation.

## What it does

This script:
- pulls recently updated contacts from HubSpot,
- sends the contact data to OpenAI for lightweight lead enrichment,
- generates a short lead summary,
- classifies the lead intent as `High`, `Medium`, or `Low`,
- writes the result back to HubSpot contact properties.

This is useful as a portfolio project because it shows hands-on work with:
- HubSpot CRM,
- inbound lead handling,
- automation logic,
- API integrations,
- AI-assisted lead qualification.

## Recommended HubSpot properties

Before running the script, create these custom contact properties in HubSpot, or rename the environment variables to match your own existing properties:

- `lead_ai_summary` (single-line text)
- `lead_ai_industry` (single-line text)
- `lead_ai_intent` (dropdown or single-line text)
- `lead_ai_last_processed` (date/time or single-line text)

## Requirements

- Python 3.10+
- A HubSpot private app token with contact read/write access
- An OpenAI API key

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Then update `.env` with your real values.

## Environment variables

```env
HUBSPOT_ACCESS_TOKEN=your_hubspot_private_app_token
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4.1-mini
HUBSPOT_API_VERSION=2026-03
LOOKBACK_MINUTES=1440
MAX_CONTACTS=25
DRY_RUN=true
LOG_LEVEL=INFO
HUBSPOT_READ_PROPERTIES=email,firstname,lastname,company,website,jobtitle,hs_latest_source,createdate,hubspotscore
HUBSPOT_PROP_AI_SUMMARY=lead_ai_summary
HUBSPOT_PROP_AI_INDUSTRY=lead_ai_industry
HUBSPOT_PROP_AI_INTENT=lead_ai_intent
HUBSPOT_PROP_AI_LAST_PROCESSED=lead_ai_last_processed
```

## Run

```bash
PYTHONPATH=src python -m hubspot_lead_automation.main
```

## Safe first run

Keep `DRY_RUN=true` the first time you run the script. That lets you confirm the enrichment output without writing anything back to HubSpot.

## Good GitHub extras you can add later

- webhook support for real-time form submissions,
- duplicate-check logic,
- lead scoring rules,
- Slack notifications for high-intent leads,
- export logs to a CSV or dashboard.

## Suggested repo name

`hubspot-lead-automation`
