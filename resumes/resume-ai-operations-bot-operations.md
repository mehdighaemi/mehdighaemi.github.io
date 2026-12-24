# Mehdi Ghaemi

**AI Operations / Bot Operations — monitoring, incident response, workflow reliability**

mehdighaemi.dev@gmail.com | https://github.com/mehdighaemi | https://mehdighaemi.github.io/

Remote worldwide contractor · Async, documentation-first · Flexible overlap confirmed per engagement

## Summary

Operator of a private Telegram bot daily and builds the
reliability layer around AI automations: heartbeat and schedule monitoring,
escalating alerts, dead-letter queues with replay, checksum-verified
backup/restore, and runbooks written for a teammate to follow under pressure.
Six engineered systems, **448/448 local tests pass** (unit,
integration, failure-mode and light-load testing) against contract-faithful test doubles built to the
documented API contracts. The bot runs daily; its monitoring layer is contract-tested and deploy-ready.


## Skills

- **Operations:** health checks, heartbeat/schedule monitoring, alert
  escalation, incident playbooks, backup/restore drills, change and handoff
  notes
- **Automation:** n8n (17 workflow JSON files across five projects; live
  import not yet tested), webhooks, header auth, HMAC, retries, error
  handling, DLQ/error workflows, idempotency, Telegram Bot API (in daily use)
- **APIs & data:** REST APIs, JSON, HubSpot/Airtable/Slack/WhatsApp contract doubles, Google Sheets (contract-tested), CRM dedupe
- **AI safety in ops:** LLM output-contract checks, confidence gates,
  human-in-the-loop approval, prompt-injection and draft-safety screening,
  eval fixtures
- **Code & QA:** Python (basic-to-intermediate; I read, modify and test
  AI-generated code), JavaScript Code nodes, failure-injection test suites
- **Make / Zapier:** transfer map only, **not live-tested**; no production claim
- Not yet: SSH administration of a client's machine — done only under your
  access rules and an agreed checklist, proven in a first scoped task

## Selected systems — live private deployment + reference implementations

**Telegram Bot Operations — private bot in daily use (2026, anonymized case study)**
- Operate a private two-user assistant bot (one primary user, me as
  operator/supervisor; allowlist only): 1-minute message checks,
  scheduled start-of-day message, follow-up only if no reply, supervisor
  copy of
  every outgoing message, nightly digest. Silence is recorded as "no reply
  yet", never as a conclusion about the user. When slow checking made the
  user feel nobody was replying, I tightened the check interval so messages
  are not left waiting.
- Built the monitoring layer as tested code: heartbeat staleness and
  clock-skew detection, missed/late/early/duplicate schedule detection, alert
  dedupe/cooldown/escalation (L1→L2→L3) with acknowledgment and recovery
  notice, log rotation/retention, and SHA-256-manifest backup/restore that
  refuses credential files and symlinks.
- Evidence: **111/111 local tests** against a contract-faithful Telegram Bot API double with
  failure injection (429 + Retry-After honored, 5xx backoff + jitter, 401
  never retried); executed restore drill on sample data: 8 files restored,
  0 mismatches, corrupted copy detected. Runbook with daily/weekly
  checklists, restart/rollback stop-conditions, 10-scenario incident
  playbook, and weekly/incident report templates.

**Voice-Agent Webhook Ops — reliability layer behind a voice receptionist (2026)**
- HMAC webhook verification, anti-replay, two-layer idempotency so provider
  retries never double-message a caller; approval gate before sensitive
  follow-ups; DLQ with idempotent replay for malformed payloads; redacted
  logs and a daily report.
- Evidence: **61/61 local tests**, 21/21 Code-node cases, 175 static checks;
  300 webhook deliveries (150 calls, each twice) at 20 concurrent: 150 booked
  exactly once, 150 duplicates suppressed, 0 errors. No live call tested.

**Workflow reliability across four n8n samples (2026)**
- CRM Lead Pipeline (HubSpot/Airtable/Slack contract doubles): search-before-create
  dedupe, human queue for ambiguous leads, DLQ + 503 on CRM failure —
  **68/68 local tests**.
- AI Inbox Triage: human approval before any send, send-claim prevents
  double-send on replayed approvals, unsafe drafts routed to humans —
  **82/82 local tests**.
- Lead Capture: retry with backoff + jitter, DLQ replay, error workflow,
  hourly health check, daily report — **65/65 local tests**.
- RAG Chatbot: refusal instead of guessing, injection blocking, handoff
  tickets with context, labeled eval fixture **45/47** correct actions —
  **61/61 local tests**.
- Each project ships an ops runbook, one-page SOP and a demo script; each
  workflow is designed so every input ends in one explicit, logged outcome.

## Availability

- Remote worldwide contractor; flexible hours; overlap confirmed per engagement
- Async-first: written status updates, incident notes and handoff documentation
- Intermediate written English, strongest in structured documentation
- Open to a small paid trial: review your logs/scheduled jobs, deliver a
  health note and one reversible change with a rollback step, approved by you
  in writing
