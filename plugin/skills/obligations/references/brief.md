Adapted from Anthropic legal/brief (Apache-2.0). Changes: the brief is built only from the room's own files, not by scanning mail, calendar, chat or a contract system, and covers what is due and what is stuck; the incident mode moves to `requests`.

# Brief: what is due, what is stuck

Read when someone asks "what's coming up", "what's waiting", "anything I need to do this week", or 這週有什麼要處理.

The brief reports from the room. It does not search mail, calendars or chat, and it does not post or send itself anywhere. If the user wants something from those sources included, they hand it over.

## Sources, in order

1. `obligations/register.csv` through `scripts/ics.py --list`, with dates adjusted as in `renewal-dates.md`.
2. `decisions/`: lines with a status other than final (for example `ready_to_sign` with no `signed` after it), G3 questions with `Decided by: pending`.
3. `requests/`: open cards, their deadlines and owners.
4. `playbook/`: rows still `template` or `proposed` that were used on a live contract.

## What goes in

**Act now.** Anything whose send-by or due date is within 13 days, or already past. Overdue items first. Each line: what, by when, owner, and the one decision needed.

**Stuck.** Things waiting on a person, with how long they have waited:

- Contracts marked ready to sign and not signed after 7 days.
- Signed by us, counterparty copy not back.
- Decisions pending with the decider or an approver.
- Request cards with a deadline inside 14 days and no recorded step.
- Lawyer briefs written and not yet acted on.

Name who the matter waits on, from the room's files. Do not chase them; the person reading the brief does that.

**Coming up.** Notice dates and duties 14 to 89 days out, grouped as in `renewal-dates.md`.

**Debt the room is carrying.** One or two lines, only if non-zero:

- Contracts that went RED only because a position had no `approved` row (R6 or test T4) since the last brief. Each decision written back reduces this.
- Matters signed outside the room (the bypass count), where the room records it.
- Register rows with `unknown` dates or no owner.
- Playbook rows departed from in the same direction five or more times in 12 months (`playbook-drift.md`), as a count only.

**Nothing due.** If every section is empty, say so in one line, so the reader knows the check ran.

## Format

```
Brief — [date]

Act now
- [what] — by [date] — [owner] — decide: [question]

Stuck
- [what] — waiting on [person or role] since [date]

Coming up (14–89 days)
- [what] — send by [date] — [owner]

Room debt
- [n] contracts RED for missing approved positions; [n] register rows with unknown dates

Not checked: mail, calendar, chat (not part of the room)
```

Keep it to what fits on one screen. Every line has a date and a next step, or it does not belong.

## Topic questions

"What have we agreed about X?" or "what is our position on Y?" is a lookup in the room, not a brief:

- Positions: `playbook/` rows on that topic, with their state. A `template` row is not the company's position yet; say so.
- Precedent: `decisions/` lines and `observed` rows that touch it, with dates and who decided.
- Law: the room's `jurisdictions/` notes, with their `verified_date` and `official_check`.

Say what was not found. If the question needs current law that the room does not hold, it goes to `requests` as a question the room cannot answer.

## Incidents

A data breach, a lawyer's letter, a regulator's call or a threatened claim is not a brief. Send it to `requests` at once: the deadline is set first, and the escalation lookup decides the level.

## What the brief never does

- Decide whether to renew, cancel or sign.
- Mark anything done on anyone's word but the owner's.
- Volunteer opinions about contracts nobody asked about. Unprompted items come only from the register's dates and the room's own status fields.
