# Marist — WhatsApp AI Assistant

Marist is an AI-assisted WhatsApp business enquiry assistant for IMADI Tech. It can answer project questions with Claude, route common hiring/pricing enquiries, optionally log lead summaries to a Google Sheet webhook, and alert the operator when a message matches configured high-risk keywords.

## Important limitations

- Keyword matching is only a rough alerting aid. It is **not** a reliable crisis detector, medical service, or substitute for human review.
- Conversation history and message de-duplication are held in process memory. They are lost on restart and are not shared across multiple workers. Use one worker until persistent storage is implemented.
- This repository contains integration code, not proof of a live WhatsApp account or production deployment. Verify the Meta webhook, credentials, message delivery, and privacy pages in the actual deployment before launch.
- The optional Google Sheets webhook is an external data processor. Serious-keyword matches may also be forwarded to the configured operator via WhatsApp. Configure these flows only after reviewing access controls and retention.

## Features

- Meta WhatsApp Cloud API webhook verification and inbound message handling.
- Meta `X-Hub-Signature-256` validation using `META_APP_SECRET`.
- Claude Messages API responses (default model: `claude-haiku-5-5`).
- Configurable operator alert number and verification token.
- Optional lead logging to a private Google Sheet webhook.
- Public `/privacy` and `/data-deletion` information pages.

## Local setup

Python 3.11+ is recommended.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Set environment variables from `.env.example` in your shell or hosting provider. Do not commit real credentials.

Run locally with `python app.py`. Run tests with:

```bash
python -m unittest discover -s tests -v
```

## Required production configuration

- `VERIFY_TOKEN`: a long random value used for Meta's GET webhook challenge.
- `META_APP_SECRET`: Meta app secret used to validate every POST webhook signature.
- `WHATSAPP_TOKEN`: WhatsApp Cloud API access token.
- `PHONE_NUMBER_ID`: WhatsApp phone-number ID.
- `ANTHROPIC_API_KEY`: Anthropic API key.
- `MARIA_NUMBER`: operator alert destination in international format, digits only.

Optional:
- `ANTHROPIC_MODEL`: defaults to `claude-haiku-5-5`.
- `SHEET_WEBHOOK_URL` and `SHEET_WEBHOOK_KEY`: enable Google Sheets logging only when configured.

## Meta webhook

Set callback URL to `https://YOUR-DOMAIN/webhook`, subscribe to the WhatsApp `messages` field, and use the same `VERIFY_TOKEN` configured in the service. POST requests without a valid `X-Hub-Signature-256` signature are rejected. HTTPS is required.

## Deployment

A basic Render Blueprint is included. Add required environment variables as secret values in the Render dashboard. Never place secrets in `render.yaml`.

## Privacy and retention

Review and customize `/privacy` and `/data-deletion` for the real legal entity, processors, retention, and contact details before public use. The current in-memory conversation cache is temporary; optional Sheets logging may persist data until manually deleted. Ensure the deletion workflow actually removes the relevant sheet row before promising completion.

## Agensi

The root `SKILL.md` documents the agent skill interface and requirements. This repository still needs a real end-to-end demonstration, production configuration review, and marketplace review. Do not claim live operation or crisis-detection reliability based only on source code.
