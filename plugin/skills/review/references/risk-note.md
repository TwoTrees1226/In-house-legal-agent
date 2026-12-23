Adapted from Anthropic legal/legal-risk-assessment (Apache-2.0). Changes: the severity-times-likelihood score and its colours are removed, so impact alone sets who may accept and likelihood only orders negotiation; what remains is the impact scale, the acceptance record and the mitigation and monitoring fields.

# Risk note

Read at G3, when a point will not be changed and someone must accept it, and whenever you write an acceptance into `decisions/`.

## Why there is no risk score here

The source multiplies severity by likelihood and lets the product decide who may accept. That lets a severe risk judged "unlikely" be accepted by someone junior, and nobody at a small company is equipped to estimate likelihood well. Here:

- **Impact** sets the exposure tier, and the tier (with `authority.toml` and, where a pack defines them, the `risk.accept` rows) names who may accept.
- **Likelihood** is the decider's plain answer to "how likely is this to come up, in your view?" It is recorded and it orders negotiation. It never lowers the tier or changes who accepts.
- Exposure tiers are labelled X0 to X3 in the pack, so they cannot be confused with the routing tests T0 to T4 in `triage/references/routing.md`. Write "exposure tier X2" in records.

## Describing impact

Say what happens if the risk occurs, in the company's terms, before any label. Measure against the contract's value and against the company, whichever is worse.

| Impact | Plain test |
|---|---|
| Negligible | An annoyance; handled in ordinary work |
| Limited | A small, bounded cost; no customer or regulator notices |
| Material | A cost you would report to the CEO; a customer might notice |
| Severe | A large or unbounded cost, a lost key customer, a regulator's interest, or a director's personal exposure |
| Existential | Could stop the business or a main product line |

If you cannot say where the exposure stops (no cap, or a cap emptied by what sits outside it), say "cannot be bounded". That is itself a finding; in the SaaS pack it can fire `exposure_unbounded`.

Map the impact to the room's tiers as the room defines them. Do not invent a mapping. If the room has no tier definitions, give the impact in words and let G3 name the accepter from `authority.toml`.

## Contributing and reducing factors

List both, briefly, because the accepter needs them:

- **Makes it worse:** for example, we hold their customers' personal data; the cap excludes data breach; we have no insurance for this.
- **Makes it better:** for example, the service is not critical to us; we can switch vendor within a month; our insurance covers it. A reducing factor that is only hoped for (a "we would probably renegotiate") is not a factor.

## Options to reduce it

| Option | What it changes | Cost or effort | Needs the counterparty? |
|---|---|---|---|
| e.g. add data breach to the cap at 2x fees | bounds the worst case | one negotiation round | yes |
| e.g. buy cyber insurance | transfers part of the cost | premium | no |
| e.g. internal control: no personal data in this tool | removes the scenario | process | no |

Residual exposure is the impact after the options actually agreed or done, not the options proposed. An option that is not in the signed text or not yet in place does not reduce the tier.

## The acceptance record

An acceptance without a record will be asked again, or worse, assumed. Write one line to `decisions/<year>.jsonl` at G3, in the same turn, with:

1. **Exposure in one sentence**, plain words, including the amount or "cannot be bounded".
2. **Exposure tier** as the room defines it, and the clause and quoted span.
3. **Why it is accepted**, in business language: for example, the customer is strategic and will not move, and the exposure is covered by insurance.
4. **What would reduce it** if circumstances change, and whether anything was agreed.
5. **Who accepted, their authority, and the date.** The authority is the band or row that allows them to accept, from `authority.toml`. Add `legally_qualified` as `_core/decider-model.md` requires.

Also record the decider's likelihood answer, the document's sha256 and, if a watch is needed, the trigger (below). "Approved" alone is not a record.

## Monitoring

If the risk can grow, name the event that should bring it back to the accepter: the vendor is acquired, our data volume passes a level, a renewal comes up, a law changes. Put any dated trigger into `obligations/register.csv` with an owner. Do not invent a review calendar for risks that cannot change.

## When the matter needs a lawyer

The answer becomes "ask a lawyer" only when a trigger in `authority/escalation.toml` fires or the user asks. The source's lists of when to call outside counsel map onto those triggers:

| Source's reason | In this room |
|---|---|
| Lawsuit, investigation, regulator inquiry, criminal exposure | `litigation_or_threat`, `regulator_or_authority_contact`, `criminal_exposure` |
| Board or shareholder matters, M&A | `shareholder_or_board_resolution`, `financing_or_ma_document` where the pack enables them |
| Data breach | `personal_data_breach` |
| Material financial exposure | `amount_above`, and `exposure_unbounded` where enabled |
| Unfamiliar jurisdictions | `foreign_governing_law` where enabled; otherwise R4 makes it a decision, not an escalation |
| Novel legal question, specialist area | Not a trigger. Level 2 with the open question stated; the decider may choose a lawyer, and may add a trigger through `setup` |

Do not escalate because a matter feels serious, and do not hold back a level-3 brief because it feels minor.

When the decider does want a lawyer, the brief (`_core/output-levels.md`, level 3) can add what to look for in one: experience in this kind of contract and in the governing law; no conflict with the counterparty; a fixed fee for answering the brief's three questions; and the budget line from `room.toml`.

## Marking

Do not mark a note "privileged" or "attorney work product" because it discusses legal risk. In most places a note written by a non-lawyer is not protected, and the rules differ by jurisdiction. Mark it confidential and internal. Messages with an outside lawyer may be protected; keep them separate from ordinary business mail.
