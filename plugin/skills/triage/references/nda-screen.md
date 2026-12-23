Adapted from Anthropic legal/triage-nda and claude-for-legal commercial-legal/nda-review (Apache-2.0). Changes: the screen records findings against the room's playbook rows and reserved triggers; it no longer assigns GREEN, YELLOW or RED, uses no built-in "market default" positions, and drops US-specific remedies language.

# NDA screen

Read at triage step 2 when the document is called an NDA, a confidentiality agreement or 保密協議, and use it for step 4 in place of the general dimension list.

This screen produces findings. It does not produce a colour. The colour comes from `scripts/route.py`, which only lowers RED when the findings carry no enabled trigger and every material dimension has an `approved` playbook row. A clean screen against `template` rows is still not GREEN.

## 1. Is it really an NDA?

The most common NDA mistake is that the document is not an NDA. Before reading any confidentiality term, look for obligations that have nothing to do with keeping information secret:

| Found in the "NDA" | Record as | Likely trigger to record |
|---|---|---|
| Non-solicitation of staff or customers, non-compete, exclusivity, "no talks with others" (standstill) | finding, dimension `TERM` | R3 |
| A licence, an IP assignment, "feedback" or "improvements" belonging to them, a broad residuals clause | finding, dimension `IP` | R2 (and `ip_assignment_out` if we assign) |
| Liquidated damages, a penalty, an indemnity | finding, dimension `REF` or `LIA` | R1 if one-sided or above the R1 number |
| Prices, minimum orders, a plan to develop something together, a right of first refusal, most-favoured terms | retype per `mislabels.md` | per the new type |
| Audit rights over our systems or premises | finding, dimension `AUD` | S2 if the pack enables it |
| Foreign governing law or a foreign forum, arbitration seated abroad | finding, dimension `LAW` | R4 (pack calibration may exempt) |
| Investment, acquisition or employment context | stop the NDA screen | `financing_or_ma_document` or `employment_termination_or_dispute` if enabled |

If anything in the second or third column appears, say in the first line of the output: "This is labelled an NDA but also contains [what]." The `decision_type` is then the one that fits the whole document, not `nda.*`.

## 2. Which direction?

A one-way NDA is not wrong in itself. Ask the requester, once, together with the other missing facts:

1. Will we show them anything of ours (product, roadmap, architecture, prices, customer lists)?
2. Is this a limited disclosure in one direction only, for example they show us a requirements document?
3. Is it about investment, an acquisition, a loan or someone's employment? If yes, this screen does not apply.

Record the answer as a fact from the user. If we disclose and the NDA protects only them, that is a finding against the direction row (`NDA-DIR-01` in the SaaS pack).

## 3. The screen

For each line, write one finding `{dimension, finding, quoted_span, location}` and the state of the matching playbook row. An absent clause is a finding.

| Check | What to look for | Dimension |
|---|---|---|
| Definition | Is everything disclosed confidential, whether marked or not? If marking is required, is there a short window to confirm oral disclosures in writing? Does the definition capture public or independently developed information? | CONF |
| Exceptions | Five exceptions: already public through no fault of ours; already ours before disclosure; independently developed; lawfully received from a third party; disclosure required by law or a court, with notice to them where allowed. Missing "independently developed" or "required by law" matters most. | CONF |
| Purpose and use | Use limited to a stated purpose. Disclosure limited to people who need to know and are bound by similar duties: employees, contractors, professional advisers, and affiliates if needed. | CONF |
| Standard of care | Reasonable care, or the care we use for our own information. Flag duties we cannot keep, such as encrypting every message or keeping access logs. | CONF |
| Term | How long information can be disclosed, and how long the duty lasts after that. Flag "forever" for all information; trade secrets may be protected for as long as they remain secret. | TERM |
| Return or destruction | On request or at the end. Look for an exception for copies the law requires us to keep and for routine backups; without it, the promise cannot be kept. A sworn statement of destruction is heavier than a simple written confirmation. | TERM |
| Remedies | The other side may ask a court for an urgent order to stop disclosure: common and usually fine. Liquidated damages or penalties: record under section 1. Check that remedies run both ways in a mutual NDA. | REF |
| Fee-shifting | Who pays legal costs in a dispute, and whether it is mutual. | REF |
| Residuals | Information kept "in unaided memory" may be used. Acceptable at most when narrow: memory only, not notes or copies, and not source code, patents or personal data. | IP |
| Personal data | If personal data will be shared under the NDA, the NDA alone is rarely enough; note that a data processing clause or agreement may be needed. | COMP |
| Law and forum | Which law, which court or arbitration, and whether they are in the same place. | LAW |

For the SaaS pack, the rows to compare against are `NDA-TYPE-01`, `NDA-DIR-01`, `NDA-DEF-01`, `NDA-TERM-01`, `NDA-RES-01`, `NDA-PEN-01`, `NDA-RET-01` and `NDA-LAW-01`. If a check has no row in `playbook/`, say so: the gap is what R6 and test T4 exist to catch.

## 4. Output, in addition to the triage output

A table, one line per check: check, what the NDA says (quoted), our row and its state, and `matches`, `differs` or `missing`. Never write PASS or FAIL; never write "standard".

For each `differs` or `missing`, give the fix as wording the decider can choose at `review` G2, not as a decision. Typical fixes:

- Overbroad definition: limit to information marked confidential or that a reasonable person would understand to be confidential.
- Missing exception: add the standard wording for that exception.
- Non-solicit or non-compete: delete. If the decider will concede, limit it to active solicitation, not general job adverts, for a short period. Whether to concede is the decider's call.
- Broad residuals: delete, or limit as in the residuals check.
- Perpetual duty: replace with a fixed period, with longer protection for trade secrets.

## 5. Counterparty context

Large companies often refuse to negotiate their NDA. Whether to sign their paper unchanged is a decision for whoever the lookup names, informed by the findings, not a reason to lower anything. A smaller counterparty will often accept our template: offering "let's use ours" is usually faster than marking up theirs.

## Jurisdiction notes

- Whether a court will cut down excessive liquidated damages, whether a non-solicit or non-compete is enforceable, and how long confidentiality may run all differ by jurisdiction. Use the room's `jurisdictions/` note for the governing law. If there is none, say `[general knowledge, verify]`.
- The urgent court order mentioned under Remedies has different names and tests in different places (an injunction in common-law systems, a provisional disposition such as 定暫時狀態之處分 in Taiwan). Describe what it does, not the foreign term.
