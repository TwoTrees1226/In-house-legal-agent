---
translation_of: zh-TW
file: authority/reserved
language: en
calibrated_for: saas-tw
state: template
rule: If any item is triggered, ignore the amount and use the reserved row in the matrix (CEO decides, Legal Point Person consent)
---

# Reserved Matters

> This file explains. The switches and numbers that take effect are in `reserved.toml`; where the two differ, `reserved.toml` wins.

**No matter how small the amount, if any of the items below applies, escalate it.** A zero-value, three-year exclusive licence can pass every amount threshold in the company and still be the most dangerous document of the quarter.

## Calibration rules

The `setup` principle: **calibrate, don't rewrite.** Do only three things: delete what truly doesn't apply · add one or two industry-specific items · set the numbers in square brackets. Adding ten items will not make you safer. It will only turn every contract RED, and within a quarter everyone will be working around this document.

This pack has already added two SaaS-specific items (S1, S2). **Please do not add any more.**

---

## R1 · Liability that goes beyond the company itself

- Uncapped liability for damages or indemnity; or a cap hollowed out by carve-outs (see the boundedness test in `review`)
- The company guaranteeing someone else's debt, providing security or endorsements, or issuing a performance bond or bank guarantee above [FILL: NT$ ____ (or equivalent in your currency)]
  - Company Act (公司法) art. 16(1): unless other laws or the articles of incorporation allow it to give guarantees, a company **may not act as a guarantor at all**; if it does, the responsible person is personally liable on the guarantee. [FILL: whether the articles of incorporation allow guarantees]
- Liquidated damages or service credits that can add up to more than [FILL: suggested ____% of that contract's 12-month fees]
- Lending company funds to others in any form (Company Act art. 15)

> **Jurisdiction swap:** Company Act art. 16 has no general equivalent in the US or UK; check the company's articles, board authority and corporate benefit instead.

## R2 · Transferring or encumbering intellectual property and data

- Assigning any rights in our platform, core code, models or improvements derived from them; or granting an exclusive licence
- Handing over source code, source code escrow, or letting the customer modify or self-deploy our core code
- The customer asks to own the "deliverables", and the deliverables include shared platform components or general features
- Using customer data or personal data outside the specified purpose (for example, to train a general-purpose model) without a legal basis or the data subject's consent (Personal Data Protection Act (個人資料保護法, PDPA) art. 20)
- Cross-border transfer of personal data to [FILL: regions the company has not assessed], or the other side requires the data to be stored only in a specific country (data localisation)
- Special categories of personal data (medical records, healthcare, genetics, sex life, health checks, criminal records; PDPA art. 6)

> **Jurisdiction swap:** PDPA arts. 6 and 20 are Taiwan rules; look up the purpose-limitation, special-category and cross-border transfer rules of the data protection law that applies to you (for example, the GDPR in the EU).

## R3 · Taking away the company's exits

- Auto-renewal for longer than [FILL: suggested 1 year] with no opportunity to give notice of non-renewal
- A minimum purchase commitment by us (as buyer) above [FILL: NT$ ____] or longer than [FILL: 12] months
- Exclusivity, most-favoured-customer (MFN) clauses, non-compete, or non-solicitation longer than [FILL: 12] months
- We cannot terminate if the other side has a change of control, or a change of control on our side needs the other side's consent (this affects fundraising and M&A)
- Incorporating a document **that the other side can change on its own, without notice, and without giving us a right to exit** (for example, "subject to Party A's Supplier Code of Conduct as amended from time to time")

## R4 · Moving the governing law or the place of disputes

- The governing law is not the law of the Republic of China (Taiwan)
- The seat of arbitration or the court with jurisdiction is outside Taiwan; or is in a place where the other side **has no assets at all**
- Involves countries, entities or persons on export control or economic sanctions lists
- **Calibration on the buying side (a SaaS company runs into this almost every week):** when buying from a well-known international vendor on standard, non-negotiable online terms (click-through), with a first-term commitment ≤ [FILL: the buy-side X], foreign governing law **does not trigger R4**. Instead, the Legal Point Person keeps one X1 acceptance record, which carries over to later orders from the same vendor. Without this calibration, every cloud tool will turn RED and this list will be worked around within a month.

> **Jurisdiction swap:** Taiwan is not a party to the New York Convention (foreign awards are recognised under its Arbitration Act (仲裁法)); outside Taiwan, check the New York Convention status of the counterparty's country, and read "the law of the Republic of China (Taiwan)" as your own home law.

## R5 · The other side is a regulator or a regulated entity

- Government agencies, state-owned enterprises, schools and other customers subject to the Government Procurement Act (政府採購法)
- Financial institution customers such as banks, insurers, securities firms and electronic payment providers (their outsourcing rules will require clauses on regulator audit rights, data location, exit and transition on termination, and so on)
- Healthcare providers, or customers that handle medical records
- Any contract that requires prior filing, a licence, or regulator consent before it can be performed

> **Jurisdiction swap:** For government customers, look up your local procurement rules (e.g., US FAR; UK Procurement Act 2023). For financial-sector customers, look up EU DORA and the EBA outsourcing guidelines, or the US interagency third-party risk guidance.

## R6 · No measurable baseline to compare against

- An important dimension of the contract has **no `approved` row** in the playbook. `template` and `proposed` rows do not count.
- This one will trigger often early in adoption — that means the system is working, not failing. Every decision written back to the playbook makes it trigger one time less.

---

## S1 (SaaS-specific) · Closing the deal with "things not built yet"

- Promising unreleased features or product roadmap dates in the contract, or tying custom development to whether the subscription takes effect or gets paid
- Why it is reserved: once such a promise slips, it is a breach, and it often holds up revenue recognition and payment for the entire subscription. Sales is most tempted to write this at month-end to close a deal.

## S2 (SaaS-specific) · Security and compliance statements and commitments

- Stating or warranting that we hold certifications or audit reports **we have not yet obtained** (for example ISO/IEC 27001, SOC 2)
- Allowing the customer or its designees to audit on site, or to penetration-test our production environment
- A deadline to notify a security incident or personal data breach shorter than [FILL: suggested 24] hours, or a requirement to deliver a full forensic report within [FILL: 72] hours of notice
- Answering "yes" on a security or due diligence questionnaire for a control that has not been implemented
- Why it is reserved: these answers become part of the contract, or statements that can be cited against us; an answer that doesn't match actual practice is what the other side will rely on when something goes wrong.

---

## Deletion and adjustment log

| Date | Who | What was done | Why |
|---|---|---|---|
| [FILL] | [FILL] | e.g., deleted R5 healthcare providers | We don't serve the healthcare industry |
