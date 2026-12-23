Adapted from Anthropic legal/compliance-check (Apache-2.0). Changes: the US and EU law summaries are replaced by a lookup in the room's `jurisdictions/` notes, the "proceed" verdict is replaced by the three output levels, and the processor-terms and data-request checklists are made jurisdiction-neutral.

# Compliance check: "can we do X?"

Read when someone asks whether a plan is allowed: a new feature, a marketing campaign, a new tool that will hold customer data, sending data abroad, using customer logos, a referral reward.

## 1. Facts first, asked once together

- What exactly will we do, starting when?
- Whose personal data is involved, what kind (contact details, ID numbers, health, children's data, location), and roughly how many people?
- Which countries: where the company is, where the people are, where the data will be stored or accessed.
- Which outside companies are involved (a vendor, a platform, a partner).
- Is there a contract, a customer promise or a policy already touching this?

## 2. Sort the question before applying law

Size the answer to the question.

- **A legal question:** the law may forbid it or set conditions. Use the steps below.
- **A contract question:** the law allows it, but a signed contract may not. Check `contracts/` and `obligations/` first: a customer agreement may forbid new subprocessors, data leaving the country, or use of their name.
- **A policy question:** the law is silent and the company sets its own rule. Answer from `policies/` or send it to `policies`.
- **A business question with a light legal overlay:** a product name, a campaign tone. Give the one legal point that matters in a few sentences.

A plain "yes, with this one condition" is a good answer. Do not run every item below for a question that needs one.

## 3. Find what applies

1. The room's `jurisdictions/` notes for each country in the facts. Quote the note and give its `verified_date` and `official_check`. If a note is older than a year, say so.
2. `policies/` for the company's own rules.
3. `authority/reserved.toml`: data transfers, special categories of data and use outside the original purpose are often reserved (R2 in the default room); security claims and certifications may be (S2 in the SaaS pack).
4. Where the room has no note, give the general position labelled `[general knowledge, verify]`, name the law you believe applies, and make filling the gap a step. Do not present another country's rules as if they applied here.

Common areas to check, in any country: a legal basis or consent for collecting and using personal data; telling people what is collected and why; using data only for the purpose it was collected for; sending data abroad; special categories of data; direct marketing consent and opt-out; data breach notification duties; rules for promotions, prizes and price claims; sector rules (finance, health, education, government customers).

## 4. Output

Open with the level from `_core/output-levels.md`, never "proceed" or "allowed".

| Section | Content |
|---|---|
| What applies | Each rule or contract term, why it applies, and its source (room note, contract clause, or `[general knowledge, verify]`) |
| Requirements | Each requirement, whether it is met, not met, or unknown, and what to do |
| Approvals | Who must approve, from `authority.toml`, `reserved.toml` or the policy owner |
| Open questions | Facts we still need |
| Lawyer questions | If the level is 3, the three questions for the lawyer |

Run `route.py` with the request's findings when a reserved or escalation trigger may be involved, as in requests step 3.

## 5. Processor terms checklist

Use when an outside company will hold or handle personal data for us (or we for a customer). Most data protection laws expect a written agreement; the exact list varies, so check the room's note. Typical contents:

- What data, whose, for what purpose, for how long.
- They act only on our documented instructions.
- Their staff are bound to confidentiality.
- Security measures, described, not just "reasonable".
- Subprocessors: our approval, or notice with a right to object; they stay responsible for them.
- Help with data subject requests and with incidents.
- Breach notice to us fast enough for us to meet our own legal deadline; check the deadline in the room's note.
- Return or deletion at the end, with a deadline, and confirmation.
- Our right to audit, or to receive an independent audit report.
- Where the data is stored and accessed from, and the mechanism the law requires for transfers abroad.
- Liability for data breaches consistent with the main agreement's cap (check what sits outside the cap).

When we are the processor for a customer, the same list tells us what we are promising. Breach-notice deadlines shorter than our real capability and audit rights over our production systems are common commitments we cannot keep.

## 6. Data subject requests

When a person asks to see, correct, delete, or stop the use of their data:

1. Identify what they ask for and which law applies (where they are, where we operate).
2. Record the deadline as a register row now. Deadlines differ by law and request type; take them from the room's note or mark `[general knowledge, verify]`. (Taiwan's Personal Data Protection Act, art. 13, sets short periods, around 15 days for access and 30 for correction or deletion, extendable once; `[general knowledge, verify]`.)
3. Verify identity proportionately. Ask only for what is needed.
4. Find the data across systems, including vendors who hold it for us.
5. Check reasons we may not comply in whole or part: a legal duty to keep records, a dispute or a preservation duty, other people's rights. A refusal states its legal basis and is a decision for the decider, not a template.
6. Respond using `response-templates.md`, and keep a record of the request and the response.

Escalate by lookup only. A request from a regulator rather than a person, or one tied to a dispute with an employee, can fire an escalation trigger; the lookup decides.
