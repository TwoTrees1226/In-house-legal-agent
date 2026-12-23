---
name: obligations
description: "Turn signed contracts into a register of dates and duties, then answer what is due and set up reminders: renewals, notice deadlines, payment and reporting duties. Use after signing, or when someone asks what is coming up. 合約管理、到期、續約、提前通知、義務追蹤、自動提醒。"
output: "rows in obligations/register.csv and contracts/index.csv; due list or weekly digest; .ics calendar file with reminders"
---

# Obligations

Before starting, read the five files in `_core/` unless they are already in this conversation.

## Two jobs

**Extract** after a contract is signed. **Answer** when someone asks what is due.

## Extract

1. Read the signed file in full, schedules included. Record the sha256.
2. For each duty with a date or a trigger, add one row to `obligations/register.csv`. Columns are fixed by the header; do not add columns.
   - `obligation`: what must be done, in one plain sentence.
   - `owner`: a role from the company, never "legal". Ask if unclear.
   - `due_date` or `recurrence`; `notice_days` for anything that must be given before a date.
   - `source_clause`: the clause number, so anyone can check.
3. Always look for: term end, auto-renewal and the notice to stop it, price changes, minimum commitments, reports or audits owed, insurance certificates, data deletion on exit, exclusivity and non-solicit periods.
4. Show the rows to the person before writing. They confirm the owner of each.
5. If `room.toml` `[reminders] method` includes a calendar file, regenerate it and say it must be imported again (`references/reminders.md`).

Read `references/extraction.md` for clause patterns in Chinese and English. When extracting a term or renewal clause, and before stating any notice date, read `references/renewal-dates.md`.

## Answer

For "what is due", compute from the register, not from memory: (read `references/brief.md` first)

`python3 scripts/ics.py --room <room> --days 90 --digest`

This lists items due or with a notice deadline in the window, nearest first, moved back off weekends and listed holidays, then the room's upkeep items. `--list` gives JSON; `--out reminders.ics` writes a calendar file with alarms before the act-by date; `--owner` limits it to one owner. Hand the file to the person; never add events to a calendar for them unless they ask. For setting up reminders or a weekly check, read `references/reminders.md`.

The answer opens with what needs action first and by when. A renewal is a notice date, not an end date: "Tell the vendor by 1 March or it renews for a year" is the useful line.

When someone asks what we have with a counterparty, read `references/vendor-check.md`. When asked whether the playbook still matches what we sign, read `references/playbook-drift.md`.

## Never

- Invent a date the contract does not state. Write `unknown` and say what is missing.
- Mark an obligation done on anyone's word but the owner's.

End with `Colour:`, `Coverage:`, `Decided by:` when the answer is about a single contract.
