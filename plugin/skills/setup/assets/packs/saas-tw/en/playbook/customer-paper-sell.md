---
translation_of: zh-TW
file: playbook/customer-paper-sell
contract_type: The customer's contract or procurement terms (enterprise procurement, group general purchasing conditions)
posture: sell
decision_type: sell.customer_paper
pack: saas-tw@0.1.0
language: en
---

# Playbook: the customer's procurement contract (seller)

**When to use:** The customer says "please use our contract" or "our company's general procurement terms". Large enterprises, financial holding companies, and listed companies almost always do this.

**First, work out what it is.** Most corporate procurement terms are written for **buying goods or commissioning works** (sale and works contracts). Applied to a SaaS subscription, they produce lots of ill-fitting clauses: acceptance, delivery, late-delivery penalties, transfer of ownership. These clauses aren't "the other side being difficult on purpose"; they come from "the wrong type of document". The most effective move is usually not to amend clause by clause, but to add an **order of precedence** clause.

**Every row is `state: template`.**

---

### CPP-TYPE-01 · Order of precedence (negotiate this first)
- dimension: change control (CHG)
- position: Add a clause: "If this contract is inconsistent with our terms of service, service description or DPA, our documents prevail on matters of service content, service levels, IP, data and the liability cap."
- fallback: Our documents prevail only on three matters: service levels, IP, and the liability cap.
- walk_away: The customer's terms take full precedence and our documents are only reference attachments. → Go back to clause-by-clause review; this usually triggers R1 and R2
- why: One order-of-precedence clause can deal with twenty ill-fitting clauses at once, and saves sales two weeks of negotiation.
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CPP-LIA-01 · Liability and indemnity
- dimension: LIA
- position: Same as `SUB-LIA-01`: capped at 12 months' fees, indirect damages excluded, except for intent or gross negligence.
- fallback: 24 months' fees; a separate multiple-based cap for data breaches.
- walk_away: "The Supplier shall compensate the Buyer for all losses suffered as a result (including attorneys' fees)" with no cap; or an indemnity that covers the customer's own negligence. → R1
- why: The most common wording in procurement terms is uncapped "all losses". Leaving it unchanged means using a subscription worth a few hundred thousand a year to guarantee the customer's entire business.
- law: TW-01 · TW-05
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Civil Code (民法) art. 222 (no advance exclusion of intent/gross negligence): common law generally allows excluding negligence if clear; UK B2B standard terms face the UCTA 1977 reasonableness test; many US states refuse to enforce exclusions of gross negligence or wilful misconduct. Keep the carve-out as market practice. Civil Code art. 216 (lost profits included by default): look up common-law remoteness (Hadley v Baxendale) instead, and define "consequential/indirect loss" carefully since courts read it narrowly.

### CPP-PEN-01 · Late-delivery penalties and liquidated damages
- dimension: refunds, clawbacks, penalties (REF)
- position: Late-delivery penalties don't apply to a subscription service; the SLA is handled only through service credits.
- fallback: If there is custom development or implementation milestones, liquidated damages for delay accrue at [FILL: 0.1%] per day, capped in total at [FILL: 10]% of that milestone's amount.
- walk_away: Daily penalties with no cap; or full damages can still be claimed on top of the liquidated damages (punitive liquidated damages). → R1
- why: A court can reduce excessive liquidated damages (TW-04), but that takes a lawsuit; it isn't protection you can rely on during negotiation.
- law: TW-04
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Civil Code art. 250/252 (liquidated damages, court may reduce): under the common-law penalty doctrine (UK Cavendish v Makdessi; US reasonable pre-estimate test), a court can strike the clause entirely rather than reduce it. Look up that doctrine instead.

### CPP-IP-01 · "Work product belongs to the Buyer"
- dimension: IP
- position: Only deliverables **made specifically for the customer that contain no shared platform components** (e.g., customer-specific report settings, custom documents) belong to the customer; the platform, general features, tools and know-how belong to us.
- fallback: The economic rights in the copyright of custom modules belong to the customer, but we keep a non-exclusive, perpetual right to use and adapt them, which we may use for general features for other customers.
- walk_away: All work product (including platform improvements) belongs to the customer, or the customer gets the source code. → R2
- why: This is the clause through which a SaaS company most easily gives its platform away without noticing.
- law: TW-06
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Copyright Act (著作權法) art. 12 (commissioned work belongs to contractor absent agreement): US work-made-for-hire covers employees and only nine commissioned categories, so software from contractors needs a written assignment; under UK CDPA s.11 the author owns commissioned works, so take an assignment.

### CPP-ACC-01 · Acceptance
- dimension: CHG · PAY
- position: The subscription service is treated as delivered when the account is activated, with no separate acceptance. Custom development: if the customer does not point out in writing, within [FILL: 10] business days of delivery, specifically where it fails to meet the specification, it is deemed accepted.
- fallback: Extend the acceptance period to 20 business days; allow one re-test.
- walk_away: Acceptance criteria decided by the customer alone, with no deadline, and payment conditional on acceptance.
- why: Acceptance with no deadline means the customer can delay payment indefinitely.
- law: TW-33 (warranty against defects in a works contract and the period for discovering defects)
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CPP-PAY-01 · Payment period
- dimension: PAY
- position: 30 days after invoice.
- fallback: 60 days from month-end (the norm for large companies; usually has to be accepted).
- walk_away: More than 90 days; or payment conditional on "the customer's customer paying".
- why: Annual prepayment is the cash-flow base of a subscription; being pushed to quarterly payment plus 90 days is the same as giving the customer an interest-free loan.
- law: TW-25 (limitation period) · TW-26
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Civil Code art. 205 (16% interest cap) and art. 127 (2-year limitation): look up local usury/late-payment statutes (e.g., UK Late Payment of Commercial Debts (Interest) Act 1998) and contract limitation periods (UK 6 years; US 3–6 by state).

### CPP-AUD-01 · Audit rights
- dimension: audit & financial transparency (AUD)
- position: Once a year, answered by written questionnaire, our security documentation and third-party reports (if any).
- fallback: At most one on-site audit a year, with 30 days' notice, at the customer's cost, with no access to other customers' data.
- walk_away: On-site audits without notice; or allowing the customer to run penetration tests against the production environment. → S2
- why: The staff cost of a single on-site audit can exceed a year's profit on the contract.
- law: TW-34 (outsourcing rules for financial-institution customers may require audit rights for the regulator; that falls under R5)
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Financial customers: look up EU DORA and EBA outsourcing guidelines; US interagency third-party risk guidance.

### CPP-REF-01 · References to documents the customer can change on its own
- dimension: CHG
- position: We are bound only by the version in force at signing; later revisions require our written consent.
- fallback: We must be notified of later revisions, and if we don't agree we may terminate and get back prepaid fees.
- walk_away: "The Supplier shall comply with the Buyer's supplier code of conduct and information security standards, as amended from time to time", with no notice and no exit. → R3
- why: A clause like this signs us up in advance to any future obligation.
- law: TW-02
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Civil Code art. 247-1 (unfair standard terms void): look up UK UCTA 1977; US unconscionability doctrine; EU B2C Unfair Terms Directive.

### CPP-TERM-01 · Termination
- dimension: TERM
- position: If either party breaches, the other may terminate only if the breach is not cured within 30 days of written notice.
- fallback: The customer may terminate at will on 90 days' notice, with a refund of prepaid fees for the unused period.
- walk_away: The customer may terminate immediately for "any breach" and demand return of all fees paid.
- why: A cure period is what keeps a small problem from turning into a termination.
- law: TW-10 · TW-11
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Civil Code art. 549 (mandate terminable at will) and art. 511 (orderer may terminate works contract before completion) are civil-law specific; under common law, termination for convenience exists only if the contract grants it.

### CPP-EMP-01 · Personnel clauses and on-site staff
- dimension: employment liability pass-through (EMP) · key personnel (KEY)
- position: Our staff are directed and supervised by us; the customer may ask for staff to be replaced on reasonable grounds.
- fallback: Name key personnel, but allow replacement for reasons outside our control such as resignation or illness.
- walk_away: Our engineers work on site and are directed, scheduled and appraised by the customer.
- why: If the customer directs our staff itself, this may be treated as de facto staffing-agency or employment relationship, and the labour-law liabilities come with it.
- law: TW-12
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CPP-CONF-01 · Confidentiality
- dimension: CONF
- position: Mutual confidentiality, same as `SUB-CONF-01`.
- fallback: Accept the customer's confidentiality clause, but require it to be made mutual.
- walk_away: Only we owe confidentiality, with heavy liquidated damages for breach.
- why: One-way confidentiality gives us no protection when we have to show the customer our product roadmap or security documentation.
- law: TW-28
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CPP-INS-01 · Insurance requirements
- dimension: LIA
- position: Commit only to the types and amounts of insurance we actually hold.
- fallback: Obtain the required insurance within [FILL: 90] days after signing.
- walk_away: Committing to insurance we don't have and can't buy (e.g., very high-limit cyber liability insurance).
- why: An insurance commitment is a statement of fact; if it isn't true, that is a breach. Have finance check the current policies first.
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CPP-LAW-01 · Governing law and jurisdiction
- dimension: LAW
- position: Laws of the Republic of China (Taiwan); Taiwan Taipei District Court.
- fallback: The Taiwan district court where the customer is located.
- walk_away: Foreign law, foreign courts or foreign arbitration (common when a foreign company's Taiwan subsidiary uses its headquarters' contract). → R4, E3
- why: Same as `SUB-LAW-01`.
- law: TW-21 · TW-22
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Choice of forum/arbitration: Taiwan is not a party to the New York Convention; check enforcement where the counterparty holds assets.

### CPP-TAX-01 · Paper contracts and stamp duty
- dimension: PAY
- position: Sign by electronic signature.
- fallback: If signed on paper and the contract includes a works-contract element (e.g., custom development), affix stamp duty as required by law, and agree who bears it.
- walk_away: —
- why: E-signatures solve the signing workflow. A written works contract is subject to stamp duty; whether signing electronically avoids it is unresolved (TW-20), so have an accountant confirm before counting on the saving.
- law: TW-20 · TW-19
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Stamp duty (TW-20) is Taiwan-specific; most jurisdictions have none for ordinary commercial contracts.

---

## Two kinds of customer to escalate straight away

- **Government agencies, public schools, state-owned enterprises**: the Government Procurement Act (政府採購法) applies, and the contract templates and penalties are mostly non-negotiable. → R5 (TW-35)
- **Banks, insurers, securities firms, electronic payment providers**: the customer is bound by financial regulators' outsourcing rules and will ask for audit rights for the regulator, data location requirements, and transition assistance after termination. → R5 (TW-34)

> **Jurisdiction swap:** Government customers: look up US FAR, UK Procurement Act 2023. Financial customers: look up EU DORA and EBA outsourcing guidelines; US interagency third-party risk guidance.
