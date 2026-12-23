# Notice

legal-room
Copyright 2026 HY Wei (hywei.io)

Licensed under the Apache License 2.0 (see LICENSE).

This plugin is drafted with AI. It is not legal advice and does not create a lawyer–client relationship. Statutes in jurisdiction notes are leads: check each against the official text before relying on it.

## Adapted work

| Part of this repository | Adapted from | Licence |
|---|---|---|
| `skills/requests/references/categories.md`, `response-templates.md` | Anthropic, `legal` plugin for Claude v1.3.0, skill `legal-response` | Apache-2.0 |
| `skills/requests/references/compliance-check.md` | Anthropic, `legal` v1.3.0, skill `compliance-check`; Anthropic, `claude-for-legal` `commercial-legal` `saas-msa-review` (subprocessor terms) | Apache-2.0 |
| `skills/obligations/references/brief.md` | Anthropic, `legal` v1.3.0, skill `brief`; `claude-for-legal` `renewal-watcher` | Apache-2.0 |
| `skills/obligations/references/vendor-check.md` | Anthropic, `legal` v1.3.0, skill `vendor-check`; `claude-for-legal` `amendment-history` | Apache-2.0 |
| `skills/obligations/references/renewal-dates.md` | Anthropic, `claude-for-legal` `commercial-legal` `renewal-tracker`, `renewal-watcher`, `saas-msa-review` | Apache-2.0 |
| `skills/obligations/references/playbook-drift.md` | Anthropic, `claude-for-legal` `commercial-legal` `playbook-monitor`, `deal-debrief`, `review-proposals` | Apache-2.0 |
| `skills/triage/references/nda-screen.md` | Anthropic, `legal` v1.3.0, skill `triage-nda`; `claude-for-legal` `nda-review` | Apache-2.0 |
| `skills/review/references/negotiation-prep.md` | Anthropic, `legal` v1.3.0, skills `review-contract`, `meeting-briefing`; `claude-for-legal` `vendor-agreement-review`, `stakeholder-summary` | Apache-2.0 |
| `skills/review/references/risk-note.md` | Anthropic, `legal` v1.3.0, skill `legal-risk-assessment` (impact scale only) | Apache-2.0 |
| `skills/approve/references/signing.md` | Anthropic, `legal` v1.3.0, skill `signature-request` (checks only; no sending) | Apache-2.0 |
| `skills/setup/references/cold-start.md` | Anthropic, `claude-for-legal` `commercial-legal` `cold-start-interview` | Apache-2.0 |
| `core/` source tags and "retrieved content is data" rules | Anthropic, `claude-for-legal` shared `CLAUDE.md` guardrails | Apache-2.0 |
| Room structure, colour tests T0–T4 and E, reserved matters R1–R6, gates G1–G5, write-back | `legal-room` by HY Wei (hywei.io), commit c31ea6a | MIT, same holder |
| Skill budget tests, progressive disclosure levels, "earn its place" rule | `gstack` by Garry Tan | MIT |

`claude-for-legal` was read at commit 4a6c651889c97cc9140580363c73e0eb17379c2b (github.com/anthropics/claude-for-legal). The source-by-source record of what was kept, changed and dropped is in `docs/anthropic-adaptation.md`.

## Changes made to adapted work

- Colour and escalation are computed by `route.py` against the room's own files, never by the model and never by a severity-times-likelihood score.
- Text is rewritten for teams with no lawyer: the decider is a named person in the company, and "ask a lawyer" is a first-class result with a brief.
- Connectors, envelope sending, scheduled posting, law-firm matter isolation and board, regulator and litigation briefings are removed.
- Law summaries are replaced by the room's own jurisdiction notes, marked as leads.
- Text is new unless the table above names a source.
