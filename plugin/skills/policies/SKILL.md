---
name: policies
description: "Write and keep the company's internal legal guidance, then answer staff questions from it: when an NDA is needed, who may sign, how to handle customer data, gifts, using AI tools. Use to draft a policy or answer 'am I allowed to'. 內部規範、法務指引、員工問答、能不能這樣做、作業辦法。"
output: "policies/<topic>.md with owner, date and status; answers that cite the policy section"
---

# Policies

Before starting, read the five files in `_core/` unless they are already in this conversation.

## Two jobs

**Write** a policy. **Answer** a question from the policies the company has.

## Write

1. Start from what is already in `policies/`: an industry pack installs drafts there (`status: draft` or `state: template`). Otherwise start from `references/starter-topics.md`.
2. Ask the decider three things before drafting, one at a time: who it applies to, what the one rule is that matters most, and who answers questions about it. Do not draft a policy nobody owns.
3. Draft short. One page, rules first, examples second, no recitals. Each rule says who does what, and what to do when unsure.
4. Save as `policies/<topic>.md` with a header: `owner`, `approved_by`, `date`, `status` (`draft` or `approved`). It becomes `approved` only when the decider says so in this conversation.
5. If the policy touches authority (who may sign, spend or commit), the numbers live in `authority/*.toml`, not in the policy text. The policy points to them. One source of truth.

## Answer

1. Find the policy that covers the question. Quote the rule and its section.
2. If no approved policy covers it, say so. Give the answer the draft or the pack suggests, labelled as a suggestion, and name who should decide.
3. If the question fits a scenario in `../triage/references/escalation-scenarios.md` (a dispute, a regulator, someone's employment ending), do not answer from policy. Run `route.py` and answer at the level it returns (`_core/output-levels.md`).
4. When the same question is asked twice with no policy behind it, offer to write one.

## Never

- Answer a question about one employee's personal situation as if it were policy. That goes to the decider.
- Write a policy that contradicts `authority.toml`. Point out the conflict instead.
