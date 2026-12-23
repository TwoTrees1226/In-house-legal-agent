---
name: approve
description: "Get a finished contract signed by the right person: pre-signature check, who signs and who must agree, which chop goes on, and a signing record. Use when a deal is agreed and ready to sign or stamp. 簽核、用印申請、蓋大小章、誰簽名、核決、簽約前檢查、電子簽。"
output: "pre-signature check; signer and approvers from authority.toml; chop request; decisions record"
---

# Approve

Before starting, read the five files in `_core/` unless they are already in this conversation. If `authority/authority.toml` has `status = "unconfigured"`, stop and run `setup`.

## What this skill does and does not do

It prepares the signature and names who signs. It never signs, stamps, sends for e-signature or ticks a box for anyone. The person with authority does that. Say so once, plainly, when it matters.

## Steps

1. **Find the matter.** Look in `decisions/` and `contracts/index.csv` for the review of this document. If there is none, run `triage` first. Compute the sha256 of the file to be signed and compare it with the one the review recorded. A different hash means the text changed after review: stop and say which version was reviewed.
2. **Pre-signature check.** Read `references/checklist.md` and work through it against the document itself, not against memory of the review. Report only items that fail or that you could not check.
3. **Who signs.** Run `python3 ../triage/scripts/route.py --room <room> --findings <findings.json>` with the value and the open items, or reuse the triage result if the hash matches. The signer is the band's decider; `with` names who must agree first. Never pick a signer from a job title in the document. Read `references/signing.md` for the entity, signatory and signing-order checks and the signing sheet.
4. **Chops.** If the room uses chops (`authority/chops.toml`), say which chop goes on, who keeps it, and what the keeper needs before stamping: the final file, its hash, the approval line. A company seal on an unapproved version is the failure this step exists to prevent.
5. **Record.** Append one line to `decisions/<year>.jsonl`: document title, counterparty, sha256, signer, approvers, chop, date, and `status = "ready_to_sign"`. After the person confirms it was signed, update the status to `signed`, add a row to `contracts/index.csv`, and hand off to `obligations`.

## Output

Open with the level from `_core/output-levels.md`. Then, in this order:

- Who signs, who agrees first, which chop.
- What failed in the check, with the clause.
- The approval message the requester can send to the approvers, in the room's language, ready to paste.

End with `Colour:`, `Coverage:`, `Decided by:`.

## Never

- Treat "the boss said OK" in chat as an approval unless the boss is the person typing.
- Move a matter to `signed` without the person saying it was signed.
- Suggest splitting one deal into smaller contracts to fit a lower band.
