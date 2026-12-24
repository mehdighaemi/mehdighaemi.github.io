# Mehdi Ghaemi

**Junior AI Automation Engineer — Python, APIs/webhooks, Claude-assisted builds**

mehdighaemi.dev@gmail.com | https://github.com/mehdighaemi | https://mehdighaemi.github.io/

Remote worldwide contractor, open to contract-to-ongoing · Flexible overlap confirmed per engagement

## Summary

Automation engineer operating a private Telegram bot daily
and builds n8n/API workflows with Claude-assisted development, documenting
decisions so a team can review them in writing. Six engineered systems, **448/448 local tests pass** against contract-faithful test doubles built to the
documented API contracts; live verification on your stack is step one of a small, fixed-scope paid trial.

## Skills

- **Core:** Python (basic-to-intermediate — I read, modify and test
  AI-generated code), REST APIs, webhooks, JSON, Claude for design, prompt
  engineering and testing
- **Automation:** n8n workflow design (17 workflow JSON files across five
  projects; live import not yet tested), header auth, HMAC, retries with
  backoff + jitter, error handling, DLQ/error workflows, idempotency,
  Telegram Bot API (in daily use)
- **Tools in the systems:** Google Sheets (contract-tested); HubSpot, Airtable, Slack
  and WhatsApp as contract-faithful test doubles, not live accounts yet
- **Documentation:** README, one-page SOP, ops runbook and handoff notes per
  project
- **Stack notes:** I have not used Cursor or Claude Code yet and would adopt
  your stack from the first real task; Gmail/Calendar/Notion not yet worked
  with; Make/Zapier are a transfer map from n8n, **not live-tested**

## Selected systems — live private deployment + reference implementations

**Telegram Bot Operations — private bot in daily use + tested monitoring (2026)**
- Anonymized case study: private two-user bot (one primary user, me as
  operator/supervisor; allowlist only) — 1-minute message checks,
  scheduled start message, no-reply follow-up, supervisor copy of every
  outgoing
  message, nightly digest. I designed the rules and timing, configured it,
  and adjust it from real feedback, using AI tooling.
- Monitoring layer as tested code: heartbeat, missed/late/duplicate schedule
  detection, alert dedupe/cooldown/escalation with acknowledgment,
  checksum-verified backup/restore; runbook, incident playbook, report
  templates.
- Evidence: **111/111 local tests** against a contract-faithful Telegram Bot API double; restore
  drill on sample data: 8 files, 0 mismatches, corrupted copy detected. The
  monitoring layer is contract-tested and ready to deploy, not claimed to be
  running live.

**CRM Lead Pipeline — n8n + HubSpot/Airtable/Slack contract-faithful test doubles (2026)**
- Webhook/email leads → validation → LLM classify/extract under a strict JSON
  contract with deterministic fallback → search-before-create dedupe →
  HubSpot contact + deal, Airtable mirror, Slack hot-lead alert; ambiguous
  leads wait for a human. Retry/DLQ/error workflow and daily ops report
  included.
- Evidence: **68/68 local tests**, 31/31 Code-node JavaScript cases executed
  directly, 227 static checks; 240 leads, 20 concurrent, 0 errors against
  contract doubles.

**AI Inbox Triage with Human Approval — n8n + Claude contract (2026)**
- AI drafts, a human sends: PII redaction, prompt-injection screening, strict
  JSON output contract, 0.70 confidence gate, draft-safety scan, Telegram
  Approve/Edit/Reject; send-claim logged before sending so replays cannot
  double-send; failures route to a human queue + DLQ, never to auto-send.
- Evidence: **82/82 local tests**, 74/74 Code-node cases, 513 static checks.
  No live Claude call yet — tested on your account in a first scoped task.

**RAG Knowledge Chatbot + Lead Capture + Voice-Agent Webhook Ops (2026)**
- **RAG chatbot:** answers only from cited source sections, refuses no-source
  questions, blocks injection, hands off with context; eval fixture **45/47**
  correct actions — **61/61 local tests**, WhatsApp contract contract double.
- **Lead capture:** authenticated webhook, idempotent dedupe, Google Sheets
  RAW writes, Telegram alerts, DLQ replay — **65/65 local tests**, 49/49
  Code-node cases.
- **Voice webhook ops:** HMAC verification, anti-replay, idempotent booking
  and CRM upsert, approval-gated follow-ups — **61/61 local tests**, 21/21
  Code-node cases; no live call tested.

## Availability

- Remote worldwide contractor; Pacific overlap confirmed in writing before start
- Async, documentation-first; intermediate written English, strongest in
  structured updates and handoff notes
- Open to a short intro call and a small scoped first task on your stack
