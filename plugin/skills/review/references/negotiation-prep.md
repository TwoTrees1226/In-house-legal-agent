Adapted from Anthropic legal/review-contract and legal/meeting-briefing, with parts of claude-for-legal commercial-legal/vendor-agreement-review and commercial-legal/stakeholder-summary (Apache-2.0). Changes: per-clause GREEN/YELLOW/RED and severity tiers are replaced by playbook-row state and impact, negotiation order is kept apart from who may accept, and every step that gathers from connectors or sends to anyone is removed.

# Negotiation prep

Read at G2 when there is more than one open point, before a call with the counterparty, or when the decider asks for a summary they can forward internally.

Nothing here changes the triage colour or who may accept a risk. Impact sets who accepts (G3). The order below only decides what to ask for first.

## 1. The deviation table

One line per open point, highest impact first. This is the working document for G2 and G3; the decider sees one point at a time.

| Field | Content |
|---|---|
| Clause | Section number and a plain name |
| They wrote | Exact quote |
| Our row | Playbook row id and its state: `approved`, `template`, `proposed`, `observed`, or `none` |
| Gap | missing / weaker than our position / weaker than our fallback / past our walk-away / different structure |
| Impact | What happens to the company if this stays, in money, time or lost options, in one sentence |
| Our ask | Proposed wording, ready to paste |
| Fallback | From an `approved` row. From a `template` row it is a suggestion and must say so. With no row: "decider to set" |
| Order | lead / trade / concede (section 2) |
| Rationale | One or two sentences we could show the counterparty |

Read the whole contract before filling the table. Clauses interact: a broad indemnity outside the cap can empty the cap; a short notice period matters only if there is auto-renewal.

Add two short lists under the table:

- **Better than our position.** Terms where they gave more than we would ask. These are what we can give back in exchange.
- **Missing entirely.** Provisions that should be there and are not: commonly assignment, termination for their breach, data return on exit, insurance, force majeure.

## 2. Ordering: lead, trade, concede

- **Lead** with points whose impact would decide whether the deal is worth doing, and anything past an `approved` walk-away.
- **Trade** points with real impact where a range is acceptable.
- **Concede** points with low impact; give them to win a lead or trade point.

Use the decider's answer to "how likely is this to come up, in your view?" only to move a point within these three groups. A point the decider thinks unlikely still keeps its impact and still needs the same person to accept it if it is not fixed. Never concede a lead point without putting it to that person at G3.

## 3. Liability cap: four separate questions

A cap is four positions, not one number. State each in the finding:

1. **What it covers.** All liability, or only direct loss, with indirect loss (lost profit, data loss) excluded or capped separately?
2. **The base, quoted.** "Fees paid in the 12 months before the claim", "fees under this order", "total fees ever paid" can differ tenfold. If the wording is ambiguous, say what the two readings are.
3. **What sits outside the cap.** Confidentiality, data breach, IP claims, indemnities. If the outside list covers the claims most likely to arise, the cap protects little; say so.
4. **Which side it protects.** Mutual, or only them?

If the playbook has a single cap row, note that the decider may want separate rows for these four.

## 4. Drafting the ask

- Change the smallest unit that works: a word before a phrase, a phrase before a sentence, a sentence before the clause. Replace a whole clause only when edits would be harder to read than a new text, and say so in the cover note.
- Firm on lead points, reasonable on the rest. An aggressive markup on every point slows the deal and teaches the counterparty that nothing is a priority.
- The rationale is written for the other side. Do not mention internal authority, budgets or what we would accept.
- Where the governing law limits a clause (for example, some laws cut down excessive penalties or void certain exclusions of liability), say so with the source from `jurisdictions/`, or `[general knowledge, verify]`.

## 5. Business-impact note

For the decider or the business owner. Under 200 words: one paragraph on what the deal is, one on the catch they would be surprised by later, and at most three things they must do or decide. No section numbers, no legal terms without a plain explanation.

| Legal finding | In plain words |
|---|---|
| Liability capped at 12 months' fees | If they cause a loss, the most we can recover is what we paid them in a year |
| No termination for convenience | Once signed, we pay for the whole term even if we stop using it |
| Auto-renewal with 60 days' notice | It renews by itself; to stop it we must tell them two months before the end |
| No IP indemnity from them | If someone claims their product infringes, they do not have to defend us |
| Subprocessors not listed | We do not know which other companies will handle our data |
| Data deleted 30 days after termination | Export what we need before we cancel |
| Service credits are the only remedy | If the service goes down, we get a small refund, not our losses |

If several people must approve (G3 can name more than one), list each and whether they have been asked yet. A note that implies everyone has approved when they have not is worse than no note.

## 6. Before a call with the counterparty

One page, prepared from the room's files and what the user tells you. Do not search mail, calendars or chat for it.

1. **The deal.** Parties, value, deadline, where the document sits (standalone, parent, child), current version and its sha256.
2. **Who is on the call** and who on our side may agree to what. Authority comes from `authority.toml` and `approved` rows only. Anything beyond that is "we will come back to you".
3. **Open points** from the deviation table, in lead/trade/concede order, with our ask and fallback. Mark every fallback that comes from a `template` row: it has not been decided.
4. **Lines we will not cross**, only from `approved` walk-aways and reserved items.
5. **Questions to ask them.** Facts we need, for example who their subprocessors are or what "fees" includes.
6. **Decisions needed from our side** before or during the call, and who makes each.
7. **Gaps.** What we have not seen: a parent agreement, incorporated terms, their latest draft.

## 7. After the call

- Write down each point agreed or conceded on the call as said, with who said it. A concession made on the call by someone without authority for it is recorded as `proposed` and goes to the right person as a G3 question.
- Action items: one owner each (a person, not a team), a date, and what it depends on. Dates that bind the company go into `obligations/register.csv`.
- Do not send minutes, action items or a revised draft to anyone. Prepare them; the user sends.
