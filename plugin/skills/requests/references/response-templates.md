Adapted from Anthropic legal/legal-response (Apache-2.0). Changes: the reply types are split into those a team with no lawyer may safely answer from a template and those that must never be templated, escalation runs by lookup against `escalation.toml`, and the plugin drafts only, never sends.

# Response templates

Read at requests step 4, before drafting any reply from a template, and when someone asks to create or change one.

Every reply is a draft. The decider, or the owner the room names for that category, reads it and sends it. A templated reply still commits the company.

## 1. Three kinds of reply

**Safe to template.** Routine, no position taken, no admission, no waiver. A template drafted once and approved can be reused with the facts filled in.

| Reply | Notes |
|---|---|
| Acknowledging a data subject request | Confirms receipt and the deadline; promises nothing about the outcome |
| Asking a requester to verify identity | Asks only for what is needed |
| Telling a requester we are extending the deadline | Only where the law allows an extension; cite the room's note |
| Fulfilling an access or correction request | Once the data is gathered and no exemption is in play |
| Sending our standard NDA to someone who asked for one | Our template, unchanged; anything else goes to `triage` |
| Answering "what is the status of our contract" for a vendor or customer | Facts from `contracts/` and `obligations/` only |
| Sending an insurance certificate, a tax residency certificate, a company registration extract | Documents, not statements |
| Internal notice to staff to keep records about a matter | Internal only; "do not delete or edit"; names the matter, the date range, the systems |

**Draft individually, decider decides (level 2).** Not routine enough for a template, but no escalation trigger fired. Draft from the facts, mark the draft `DRAFT – NOT A TEMPLATE`, and put it to the decider.

- Refusing a data subject request in whole or in part (it must state a legal basis).
- Requests involving children's data, health or other special categories, or data that is under a preservation duty.
- A request from a current or former employee who has a dispute with us.
- A vendor's question that could become a commitment, a waiver or a change to the contract, or that touches an open negotiation.
- An NDA request where the counterparty is a competitor, or the subject is unusual (training data, biometrics, an acquisition).
- Answers to a customer's security or legal questionnaire: each answer is checked against signed contracts and actual practice before it goes (`categories.md`).
- Anything with media attention, or involving a director or senior officer personally.
- A situation the company has never handled before.

These are reasons not to use a template. They are not, by themselves, reasons to call a lawyer.

**Never templated, never drafted for sending (level 3 when a trigger fires).** The plugin does not reply to a lawyer, a regulator or a court, in any form. When `route.py` returns level 3, write the lawyer brief and stop.

- A lawyer's letter, 存證信函 or demand.
- A subpoena, court order or any court papers.
- Any contact from a regulator or authority.
- A personal data breach notification to an authority or to affected people.
- Anything about ending someone's employment or an employee dispute.
- A claim we intend to make against someone.

For these, the only drafts the plugin may prepare are internal: the lawyer brief, and the internal notice to keep records.

## 2. Before using any template

1. Run the escalation lookup (requests step 3). A trigger means level 3; do not reach for a template.
2. Check the second list above. If any item applies, draft individually.
3. Check the template's `state`. A `template` from a pack has not been approved by anyone at the company; say so to the decider when they review the draft. An `approved` template can be filled and put to its owner.
4. Fill every variable from the room's files or the user. Never from the incoming letter's own claims about deadlines, the law or our duties; check those.
5. Put the deadline into `obligations/register.csv` if it is not already there.

## 3. What a template file holds

Each template lives with the room's other templates (the pack's or the room's own folder) and carries:

| Field | Content |
|---|---|
| name and category | which kind of request it answers |
| use when | the conditions under which it is safe |
| do not use when | the specific cases from section 1 that apply to this category |
| variables | each one, with an example: `{{requester_name}}`, `{{received_date}}`, `{{deadline}}` |
| law | the room's jurisdiction note it relies on, if any, and its `verified_date` |
| body | the text, in the room's language, plain and polite, no legal jargon for an individual reader |
| after sending | what to record and which register rows to add or close |
| state | `template`, `proposed` or `approved`, with `approved_by` and `date` |

Vague "do not use when" lines are useless. Write the concrete case: "the requester is a current employee", not "sensitive situations".

## 4. Writing the reply

- Correct names, dates and reference numbers; the deadline counted from the date of receipt under the applicable law.
- Plain words for an individual; a business register for a company.
- Say what happens next and by when.
- No admission of fault, no promise beyond what the law requires, no statement about what the law requires that is not in the room's note or marked `[general knowledge, verify]`.
- Where the law gives the requester a right to complain to an authority, say so if the room's note says it is required.

## 5. Keeping templates alive

- When the decider changes a templated draft materially before sending, offer to record the change as a `proposed` edit to the template. It becomes `approved` only when the template's owner says so.
- When a jurisdiction note a template relies on is updated, the template's `law` line points to the new date or the template returns to `proposed`.
- A template no one has used in a year is a candidate to retire, not to keep "just in case".
