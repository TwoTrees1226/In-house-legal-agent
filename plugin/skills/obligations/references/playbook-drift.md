Adapted from Anthropic claude-for-legal commercial-legal/playbook-monitor, with parts of commercial-legal/deal-debrief and commercial-legal/review-proposals (Apache-2.0). Changes: there is no scheduled agent and no notification; the check runs on request from the room's own `decisions/` and `playbook/`, and a proposal can become `approved` only through a person with authority to accept the exposure it allows.

# Playbook drift

Read when someone asks "is our playbook still right?", "what do we keep giving away?", or when the brief shows that the same position keeps being overridden.

The playbook the decider approved and the terms the company actually signs drift apart, silently, because nobody reconciles them after each deal. This check finds the drift and puts a specific change to the right person. It never changes a row by itself.

## 1. Collect deviations

From `decisions/` (all years in the window) take every line where a signed or ready-to-sign contract departed from a playbook row:

- G3 acceptances: a risk accepted on a clause.
- G2 answers that chose a fallback or something beyond it.
- Signed contracts whose `observed` rows differ from the `approved` row for the same clause and side.

For each, keep: clause and row id, side (buy or sell), what was signed, how it differs (direction), who decided, their stated reason, date, contract id.

When a decision is recorded, the decider may mark it a one-off (for example, a CEO exception for a strategic customer). One-offs stay in the record and are left out of the pattern count.

## 2. Find patterns

Default window: the last 12 months. Default threshold: the same row departed from in the same direction 5 or more times. With low volume, use 3 and say so; small numbers are weak evidence.

Classify each row that crosses the threshold:

- **Revise.** The departures go the same way (for example, a higher cap every time) for similar reasons. The written position no longer describes practice.
- **Clarify.** The departures go both ways, or the reasons conflict. The row is ambiguous, not wrong.
- **Discuss first.** The departures move toward more exposure, or cluster around one person, one sales push or month-end. Practice may be normalising a risk nobody meant to accept. Raise it before proposing new wording.

Also report rows still in `template` or `proposed` state that have been used on three or more live contracts. Each one has cost a decision every time; deciding it once removes that cost.

## 3. Write the proposal

One proposal per row:

| Field | Content |
|---|---|
| Row | id, clause, side, current state |
| Pattern | what was signed, how many times, over what period, the most common reason |
| Current wording | position, fallback, walk_away, quoted from the row |
| Proposed wording | specific and editable, not "consider revising" |
| Effect | what changes downstream. An `approved` row lets matching contracts go GREEN on that dimension; a wider fallback means more contracts will be signed without the decider seeing them |
| Recommendation | revise, clarify, or discuss first |
| Who may approve it | the person whose authority covers the exposure the new wording allows (below) |
| Evidence | the decision lines behind it: contract id, date, who, reason |

**Who may approve a change.** Approving a position is accepting, in advance, every contract that meets it. So the person must be one who could accept that exposure on a single contract under `authority.toml` and the room's tier rules. Impact sets this, not how often the term comes up. A fallback that allows uncapped liability needs whoever may accept uncapped liability, however routine it has become. If the row touches a reserved item, the reserved decider must approve.

## 4. Put it to the person, one at a time

For each proposal, ask one question: accept, edit, reject, or leave for later.

- **Accept or edit:** show the exact change to the row file before writing. Write it only after an explicit yes. The row becomes `state = approved` with `decided_by`, their authority, and the date. Append a line to `decisions/` saying the playbook changed and why.
- **Reject:** record the rejection and the reason in `decisions/`. Do not raise the same proposal again until a new pattern forms after that date.
- **Later:** leave the row unchanged; note it was deferred.

Then give a three-line summary: what changed, what was rejected, what is deferred.

## Never

- Change a playbook row, or its state, without an explicit yes from a person with the authority described above.
- Treat a pattern as approval. Repeated practice is `observed` evidence; only a decision makes a row `approved`.
- Count one-offs, or treat inconsistent departures as a reason to revise.
- Run on a schedule or notify anyone. The brief may show one line with the number of rows over the threshold; the check itself runs when asked.
