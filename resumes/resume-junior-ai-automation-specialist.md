# Mehdi Ghaemi

**AI Automation Specialist — n8n, Python, APIs/webhooks, CRM, RAG, bot operations**

mehdighaemi.dev@gmail.com | https://github.com/mehdighaemi | https://mehdighaemi.github.io/

Remote worldwide contractor · Async, documentation-first · Flexible overlap confirmed per engagement

## Summary

AI Automation Specialist building reliability-first n8n, API/webhook, CRM and
RAG systems. I operate a private Telegram assistant in daily use and have
engineered five production-style reference implementations behind it —
**448/448 executed tests** across six systems (unit, integration,
failure-mode and light-load) in a local test environment against
contract-faithful doubles of the documented APIs. Every workflow is designed
so each input ends in one explicit outcome — accepted, duplicate, queued for
a human, rejected with error codes, or parked in a dead-letter queue for
replay — so nothing fails silently and nothing sensitive auto-sends without
human approval. Live verification on your stack is step one of a small,
fixed-scope paid trial.

## Skills

- **Automation:** n8n workflow design (17 workflow JSON files across five
  projects; live import not yet tested), webhooks, header auth, HMAC
  verification, retries with backoff, error handling, DLQ/error workflows,
  idempotency
- **APIs & data:** REST APIs, JSON, HubSpot/Airtable/Slack/WhatsApp contract doubles, Google Sheets (contract-tested), Telegram Bot API (in daily use),
  search-before-create CRM dedupe
- **AI / LLM:** Claude prompt engineering and strict output-contract checks in
  code (no live Claude API call yet), RAG with citations and an eval harness,
  human-in-the-loop approval, prompt-injection and draft-safety screening
- **Code & QA:** Python (basic-to-intermediate; I read, modify and test
  AI-generated code), JavaScript Code nodes, failure-injection test suites,
  static workflow verifiers
- **Documentation:** README, one-page SOP, ops runbook, incident playbook and
  handoff notes per project, written for async review
- **Make / Zapier:** transfer map only — node-by-node rebuild guides from the
  n8n originals, **not live-tested**; no production claim

## Selected systems — live private deployment + reference implementations

**CRM Lead Pipeline — n8n + HubSpot/Airtable/Slack contract doubles (2026)**
- Form/webhook/email leads → validation → LLM classify/extract under a strict
  JSON contract with deterministic fallback → search-before-create dedupe
  (email, then phone) → HubSpot contact + deal, Airtable mirror, Slack alert
  for hot leads; ambiguous leads wait in a human queue instead of being
  auto-routed.
- Evidence: **68/68 local tests**, 31/31 n8n Code-node JavaScript cases
  executed directly, 227 static checks; 240 leads at 20 concurrent clients,
  0 errors, in the local test environment.

**RAG Knowledge Chatbot — cited answers, human handoff (2026)**
- Section-aware chunking + BM25 retrieval; answers use verbatim source
  sentences with document/section citations; no-source questions are refused,
  ambiguous ones clarified, prompt-injection attempts blocked, and humans get
  a ticket with context. WhatsApp/web-widget adapters follow the documented
  webhook contracts (contract doubleed).
- Evidence: **61/61 local tests**, 18/18 Code-node cases, 142 static checks;
  labeled eval fixture: **45/47** questions took the correct action (the 2
  misses were hard paraphrases refused instead of answered, listed openly).
  Fixture result, not a live-model claim.

**AI Inbox Triage with Human Approval — n8n + Claude contract (2026)**
- AI drafts, a human sends: validation, dedupe, PII redaction, injection
  screening, strict JSON output contract, 0.70 confidence gate and
  draft-safety scan before Telegram Approve/Edit/Reject; a send-claim is
  logged first so a replayed approval cannot double-send. Low-confidence or
  unsafe drafts go to a human queue + DLQ.
- Evidence: **82/82 local tests**, 74/74 Code-node cases, 513 static checks.
  No live Claude call yet; model behavior is tested on the client's account
  in a trial.

**Lead Capture Automation — n8n + Google Sheets + Telegram (2026)**
- Authenticated webhook, Persian/Arabic digit normalization, spam screen with
  audit trail, idempotent SHA-256 dedupe, Sheets writes as RAW text (input
  cannot become a formula), Telegram alert with correlation ID; retry with
  backoff + jitter, DLQ with replay, error workflow, daily report, hourly
  health check.
- Evidence: **65/65 local tests**, 49/49 Code-node cases, 372 static checks.

**Voice-Agent Webhook Ops — Vapi/Retell contract-faithful test doubles (2026)**
- HMAC-verified end-of-call webhooks, anti-replay, two-layer idempotency on
  call_id, transcript extraction under an LLM contract with fallback, CRM
  create-or-update, approval-gated sensitive follow-ups, DLQ with idempotent
  replay, redacted logs.
- Evidence: **61/61 local tests**, 21/21 Code-node cases, 175 static checks;
  300 deliveries (150 calls sent twice): every duplicate suppressed. No live
  call tested.

**Telegram Bot Operations — private bot in daily use + tested ops layer (2026)**
- Anonymized case study: a private two-user bot (one primary user, me as
  operator/supervisor; allowlist only) with 1-minute message checks,
  scheduled start/no-reply follow-up, supervisor copy of every outgoing
  message, and a nightly digest.
- Ops layer as tested code: heartbeat, missed/late/duplicate schedule
  detection, alert dedupe/cooldown/escalation with acknowledgment,
  checksum-verified backup/restore. Evidence: **111/111 local tests** against
  a contract-faithful Telegram Bot API double; restore drill on sample data: 8 files,
  0 mismatches, corrupted copy detected. The monitoring layer is contract-tested
  and ready to deploy, not claimed to be running live.

## Availability

- Remote worldwide contractor; async-first, written updates and handoff notes
- Overlap with your time zone is confirmed in writing before start
- Intermediate written English, strongest in structured documentation
- Open to a small paid trial that connects one workflow live on your accounts
  with agreed test cases
