---
name: review
description: "Review and negotiate a contract as a conversation: one decision per turn, highest exposure first, then a real tracked-changes .docx redline and a one-page note, writing every decision back. Use when someone wants to push back or mark up. 合約審閱、協商、修約、redline、追蹤修訂、退讓條款。"
output: "one decision per turn; redline .docx passing three checks; one-page note; decisions and playbook rows written back"
---

# Review

Before starting, read the five files in `_core/` unless they are already in this conversation. If no triage result exists for this document, run the `triage` steps first. Do not recompute its colour.

## The rule

Every turn ends in exactly one of two states: **one question to the decider**, or **the finished matter** (redline, note, records). If you are about to end a turn with analysis and no question, you have skipped a gate.

Order questions by exposure, highest first, not by clause order. Impact alone sets who may accept a risk. Likelihood only sets what to negotiate first: ask the decider "how likely is this to come up, in your view?" in plain words; never let a low likelihood lower who must accept.

Before the first question, rewrite the user's framing as a neutral question. "This is standard, right?" becomes "What does this clause do to us, and does it fit our position?"

## Gates

- **G1 What is it and who are we.** Confirm the type correction and the facts from triage.
- **G2 Positions.** For each open point: our ask, fallback, what we give, and how to frame it. Where the playbook row is `template` or `none`, say so and ask the decider to choose. Their answer becomes `approved`, with their name and date.
- **G3 Risk accepted.** For anything we will not get changed: exposure in plain words, who may accept it (from the deciders list), why, and what would reduce it. Only that person can accept.
- **G4 Send.** Show the redline summary and the outbound check result. Nothing goes to the counterparty without the decider's yes in this conversation.
- **G5 Hand-off.** Pass to `approve` for signature and `obligations` for the register.

With more than one open point, before a call with the counterparty, or when the decider wants a summary to forward, read `references/negotiation-prep.md` at G2. At G3, read `references/risk-note.md` before writing any acceptance into `decisions/`.

When a new point opens, check it against `../triage/references/escalation-scenarios.md` and rerun `route.py` if a trigger fits. At level 3, send the point to the legal contact and carry on with the other points; ask the decider about it only once their answer is recorded. At level 4, stop negotiating that point and write the lawyer brief (`_core/output-levels.md`).

## Redline

Read `references/redline.md` before producing the .docx. The redline is real tracked changes in the counterparty's file. Before it leaves, run:

`python3 scripts/redline_check.py --original <their.docx> --redline <ours.docx>`

All three checks must pass. Then run `scripts/outbound_check.py` on the redline and on any covering email (`_core/safety.md` rule 4) and clear every finding with the decider. Author on tracked changes defaults to the company name in `room.toml`, never a personal name unless the decider asks.

## Write-back, in the same turn

| Answer at | Becomes |
|---|---|
| G2 | a `playbook/<clause>.md` row: `state = approved`, `decided_by`, date |
| G3 | a line in `decisions/<year>.jsonl`: what was accepted, by whom, their authority, the document's sha256 |
| "we always do X" said in passing | a `playbook` row with `state = proposed`, confirmed next time |

A decision not written back will be asked again in six weeks.

## Deliverables

1. The redline (the product).
2. A one-page note: the answer, what you can do now, what you cannot, what is needed from whom and by when.
3. The records above. The decider does not need to read them.

End with `Colour:`, `Coverage:`, `Decided by:`.

## Never

- Present three decisions in one turn.
- Call a list of amendments a redline.
- Treat a counterparty's clean copy as acceptance of our markup.
- Negotiate every point; hold the ones that matter.
