---
name: marist-whatsapp-assistant
description: Operate and maintain Marist, an AI-assisted WhatsApp business enquiry assistant using Meta WhatsApp Cloud API and Anthropic Claude. Use when configuring, testing, troubleshooting, or extending this assistant.
---

# Marist WhatsApp Assistant

Marist is an integration project for an AI-assisted WhatsApp business enquiry assistant operated by IMADI Tech.

## Capabilities

- Verify Meta webhook challenges using a configured verification token.
- Validate incoming Meta webhook POST signatures with the Meta app secret.
- Send and receive WhatsApp text messages through Meta Cloud API.
- Generate short business-enquiry replies through the Anthropic Messages API.
- Route common hiring and pricing enquiries to the operator.
- Send operator alerts for messages matching a limited high-risk keyword list; matching message text may be forwarded to the configured operator by WhatsApp.
- Optionally forward lead summaries to a configured Google Sheets webhook.
- Serve privacy and data-deletion information pages.

## Setup requirements

1. Python 3.11 or newer.
2. Install dependencies with `pip install -r requirements.txt`.
3. Configure required environment variables from `.env.example`.
4. Deploy the Flask app behind HTTPS.
5. Configure Meta callback as `https://YOUR-DOMAIN/webhook`.
6. Subscribe the Meta WhatsApp webhook to the `messages` field.
7. Set Meta's webhook verification token to the same value as `VERIFY_TOKEN`.
8. Confirm `META_APP_SECRET` matches the Meta app signing webhook deliveries.
9. Run `python -m unittest discover -s tests -v`.

Never put API keys, access tokens, app secrets, or private phone numbers in source files, logs, examples, or marketplace metadata.

## Environment variables

Required: `VERIFY_TOKEN`, `META_APP_SECRET`, `WHATSAPP_TOKEN`, `PHONE_NUMBER_ID`, `ANTHROPIC_API_KEY`, and `MARIA_NUMBER`.

Optional: `ANTHROPIC_MODEL` (defaults to `claude-haiku-5-5`), `SHEET_WEBHOOK_URL`, and `SHEET_WEBHOOK_KEY`. Sheets logging is disabled unless its URL is configured.

## Safe operation boundaries

- Keyword matching is a coarse alerting mechanism only. It cannot reliably determine whether someone is at risk, and must never be represented as a clinical assessment or guaranteed crisis response.
- A human operator must review serious-message alerts promptly. Alert delivery depends on valid WhatsApp credentials and a reachable configured operator number; the keyword list is not a reliable risk detector. Do not rely on Marist as an emergency service.
- Do not invent prices, delivery promises, or service guarantees.
- Do not claim a message was delivered unless the WhatsApp API confirms it.
- Do not claim deletion is complete until the connected Sheets record and other retained copies have actually been removed.
- Do not claim the bot is live merely because source code exists.

## Known implementation limitations

- Conversation history and message de-duplication are stored in process memory and disappear on restart. They are not safe for multi-worker or multi-instance production deployments.
- The webhook handler is a lightweight implementation and should be extended to iterate every entry/change/message in batched Meta webhook payloads before relying on it at scale.
- Privacy and deletion pages are templates and must be reviewed against actual deployed data flows and retention practices.
- Included tests cover signature validation and webhook challenge behavior, not a live WhatsApp or Claude integration.

## Validation checklist before marketplace submission

- [ ] Configure secrets in the hosting provider; never commit them.
- [ ] Confirm Meta GET challenge succeeds.
- [ ] Confirm valid signed POST requests are accepted and invalid signatures rejected.
- [ ] Send and receive a real WhatsApp test message.
- [ ] Confirm Anthropic model access and API billing.
- [ ] Confirm operator alerts and optional Sheets logging.
- [ ] Verify privacy and data-deletion pages against actual behavior.
- [ ] Record a short demo showing the real integration.
- [ ] Package this file and required project files into the marketplace's requested ZIP format.
