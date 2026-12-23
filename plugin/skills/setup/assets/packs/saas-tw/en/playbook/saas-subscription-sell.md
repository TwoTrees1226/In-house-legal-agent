---
translation_of: zh-TW
file: playbook/saas-subscription-sell
contract_type: SaaS subscription (our terms)
posture: sell
decision_type: sell.subscription.standard / sell.subscription.negotiated
pack: saas-tw@0.1.0
language: en
---

# Playbook: our own SaaS subscription terms (seller)

**When to use:** The customer signs our subscription terms, terms of service, or an order form plus general terms. When the customer wants to change the terms, compare them row by row against this file.

**First, something that is often misunderstood:** Our terms are "standard-form terms". Even when the other side is a business, Civil Code (民法) art. 247-1 can still make clearly unfair terms void (TW-02). So the harsher the terms, the more likely they are to fail exactly when we need them. The positions in this playbook are deliberately kept within what a Taiwan court would probably uphold.

> **Jurisdiction swap:** Civil Code art. 247-1 (unfair standard terms void) is Taiwan-specific. Look up instead: UK UCTA 1977; US unconscionability doctrine; EU B2C Unfair Terms Directive.

**Every row is `state: template` and cannot support GREEN until someone with authority at your company confirms it.**

---

### SUB-LIA-01 · Liability cap
- dimension: liability & indemnification (LIA)
- position: Each party's total liability for everything arising from this contract is capped at **the fees the customer paid in the 12 months before the incident**.
- fallback: Raise the cap to 24 months' fees; or set a separate cap for "data breaches" at [FILL: 2–3] times 12 months' fees.
- walk_away: No cap; or a list of exceptions that takes data breaches, confidentiality obligations and indemnities all outside the cap (which amounts to no cap). → R1
- why: The cap is the only mechanism in SaaS that stops one customer's incident from sinking the company. The closer the cap is to what the customer pays, the more readily courts and customers accept it.
- law: TW-01 (**liability for intent or gross negligence cannot be excluded in advance**, so the cap clause must say "except where caused by intent or gross negligence"; leaving this out actually risks the whole clause being held void) · TW-02
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Civil Code art. 222 (no advance exclusion of intent/gross negligence): common law generally allows excluding negligence if clear; UK B2B standard terms face the UCTA 1977 reasonableness test; many US states refuse to enforce exclusions of gross negligence or wilful misconduct. Keep the carve-out as market practice. For art. 247-1 (TW-02), look up UK UCTA 1977, US unconscionability doctrine, or the EU B2C Unfair Terms Directive.

### SUB-LIA-02 · Indirect damages and lost profits
- dimension: LIA
- position: Neither party is liable for indirect, consequential or punitive damages or lost profits (including loss of business, loss of goodwill, and loss of data other than the cost of restoring it), except in cases of intent or gross negligence.
- fallback: Keep the exclusion of indirect damages, but damages from breach of confidentiality are not excluded.
- walk_away: We must compensate the customer's lost profits, with no cap. → R1
- why: Under Taiwan law, damages include "lost profits" by default (TW-05); unless the contract expressly excludes them, they will be counted.
- law: TW-05 · TW-01
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Civil Code art. 216 (lost profits included by default): look up common-law remoteness (Hadley v Baxendale) instead, and define "consequential/indirect loss" carefully since courts read it narrowly. For art. 222 (TW-01): common law generally allows excluding negligence if clear; UK B2B standard terms face the UCTA 1977 reasonableness test; many US states refuse to enforce exclusions of gross negligence or wilful misconduct. Keep the carve-out as market practice.

### SUB-LIA-03 · Service warranty and defects
- dimension: LIA
- position: We warrant that during the subscription the service will materially conform to the product documentation published at the time; if it doesn't, our responsibility is to **fix it**, and if we can't, the customer may terminate and get back prepaid fees for the unused period. We give no other express or implied warranties.
- fallback: Add two warranties: "we will not knowingly introduce malicious code" and "we will not materially reduce core functionality during the subscription".
- walk_away: Warranting the service is "error-free and uninterrupted", or that it meets specifications the customer set itself and we never confirmed.
- why: Fix-or-refund is a promise we can keep; "error-free" is a guaranteed breach.
- law: TW-01 (an exclusion clause cannot cover intent or gross negligence)
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Civil Code art. 222 (no advance exclusion of intent/gross negligence): common law generally allows excluding negligence if clear; UK B2B standard terms face the UCTA 1977 reasonableness test; many US states refuse to enforce exclusions of gross negligence or wilful misconduct. Keep the carve-out as market practice.

### SUB-SLA-01 · Availability and service credits
- dimension: service delivery & SLAs (SLA)
- position: 99.5% monthly availability, excluding announced maintenance, causes on the customer's side, and force majeure; if we miss it, we give service credits, credits are **the sole remedy**, and they total no more than 10% of that month's fees.
- fallback: 99.9% availability; credit cap raised to 25% of the month's fees; if we miss the target three months in a row, the customer may terminate and get back prepaid fees for the unused period.
- walk_away: Uncapped credits; missing the target counts as a material breach allowing a damages claim; or the SLA applies to third-party services we can't control.
- why: "Sole remedy" turns the SLA from a bottomless pit into a predictable cost. Ask the technical lead for this number: **before putting it in a contract, check the actual availability over the past 12 months**.
- law: TW-04 (credits are close in nature to liquidated damages; a court can reduce them if excessive, but don't rely on that)
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Civil Code art. 250/252 (liquidated damages, court may reduce): under the common-law penalty doctrine (UK Cavendish v Makdessi; US reasonable pre-estimate test), a court can strike the clause entirely rather than reduce it. Look up that doctrine instead.

### SUB-IP-01 · Platform and intellectual property
- dimension: IP ownership & licensing (IP)
- position: All IP in the platform, software, models and every improvement and derivative of them belongs to us; the customer gets only a non-exclusive, non-transferable, non-sublicensable right to use it during the subscription. We may use feedback the customer gives us free of charge.
- fallback: Customer feedback that contains the customer's trade secrets is excluded.
- walk_away: The customer gets ownership or exclusive rights in any platform component; the customer gets the source code or requires source code escrow. → R2
- why: The platform is the company's only asset. The most common way customers take a piece of it is "custom features belong to us".
- law: TW-06 (if there is custom development and no agreement on it, the economic rights in the copyright belong to the party that actually created the work; see `contractor-dev-buy.md`)
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Copyright Act (著作權法) art. 12 (commissioned work belongs to contractor absent agreement): US work-made-for-hire covers employees and only nine commissioned categories, so software from contractors needs a written assignment; under UK CDPA s.11 the author owns commissioned works, so take an assignment.

### SUB-IP-02 · Customer data and model training
- dimension: IP · compliance (COMP)
- position: Customer data belongs to the customer. We use it only to provide, maintain, protect and improve the service. We may use aggregated statistics **that cannot identify the customer or any individual** to improve the service. **Without the customer's written consent, we do not use customer data to train general models offered to other customers.**
- fallback: Remove our right to use aggregated statistics (give this only when the customer cares a great deal).
- walk_away: Promising that all our system logs and telemetry also belong to the customer and may not be used by us.
- why: "We don't train models on your data" is now both a selling point and a standard procurement question; better to state it clearly than to be asked.
- law: TW-18 (use beyond the specific purpose; the definition of "cannot identify")
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-COMP-01 · Personal data roles
- dimension: COMP
- position: For personal data the customer uploads, the customer is the entrusting party and we are the processor, and we process it under the attached DPA.
- fallback: Accept the customer's DPA, but check it clause by clause against `dpa-processor.md`.
- walk_away: The contract treats us as a data controller on the same footing as the customer and makes us responsible for the lawfulness of the customer's collection.
- why: The roles decide who must notify the individuals and who is responsible for collecting the data lawfully.
- law: TW-14
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Personal Data Protection Act (個人資料保護法, PDPA) art. 4 and Enforcement Rules of the PDPA (個資法施行細則) art. 8 (processor terms): look up GDPR Art. 28(3), which has a mandatory list of processor terms, and US state privacy laws (e.g., CCPA/CPRA service-provider contract terms).

### SUB-TERM-01 · Term, renewal and early termination
- dimension: termination, auto-renewal, offboarding (TERM)
- position: Annual term, renewing automatically for one year; either party may give written notice of non-renewal at least 30 days before expiry. Fees are prepaid and not refunded on early termination.
- fallback: The customer may terminate at will on 90 days' notice and get back prepaid fees for the unused period, less the discount it received for the annual term.
- walk_away: The customer may terminate at any time with a full refund; or we may not decline to renew.
- why: Annual prepayment is the root of SaaS cash flow. Have finance run the numbers on any refund clause first.
- law: TW-10 (if the service is characterised as a mandate, it is disputed in practice whether the right to terminate at any time can be excluded; state clearly the consideration that justifies "fees already paid are not refunded on termination")
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Civil Code art. 549 (mandate terminable at will) is civil-law specific; under common law, termination for convenience exists only if the contract grants it.

### SUB-TERM-02 · Data after termination
- dimension: TERM · COMP
- position: For 30 days after termination the customer can export its data; after that we delete customer data, and backups are overwritten on the backup cycle within [FILL: 90] days.
- fallback: Extend the export period to 60 days; issue a deletion certificate if the customer asks.
- walk_away: Keeping customer data indefinitely, or promising to delete all backups immediately (we can't).
- why: A deletion timeline we can actually meet is safer than an attractive "immediate deletion".
- law: TW-18 (data must be deleted once the specific purpose no longer exists) · TW-14 (return and deletion of personal data when the processing relationship ends)
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** PDPA art. 4 and Enforcement Rules art. 8 (processor terms): look up GDPR Art. 28(3), which has a mandatory list of processor terms, and US state privacy laws (e.g., CCPA/CPRA service-provider contract terms).

### SUB-PAY-01 · Payment and late payment
- dimension: payment terms, currency, taxation (PAY)
- position: Payment within 30 days of invoice, priced in New Taiwan dollars, prices exclusive of business tax. Late payments bear default interest at [FILL: 5–10]% a year; if payment is more than 30 days late and still unpaid after a written reminder, we may suspend the service.
- fallback: Extend the payment period to 60 days (common with large companies); give another 15 days before suspending the service.
- walk_away: A payment period over 90 days, or the customer may withhold payment without giving reasons.
- why: The right to suspend the service is the only effective collection tool. The agreed interest rate may not exceed 16% a year (TW-26). The limitation period for claims on receivables may be only 2 years (TW-25), so finance should watch the ageing of receivables.
- law: TW-26 · TW-25
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Civil Code art. 205 (16% interest cap) and art. 127 (2-year limitation): look up local usury/late-payment statutes (e.g., UK Late Payment of Commercial Debts (Interest) Act 1998) and contract limitation periods (UK 6 years; US 3–6 by state).

### SUB-PRICE-01 · Price changes on renewal
- dimension: pricing volatility & escalators (PRICE)
- position: We may adjust prices on renewal, with notice 60 days before expiry.
- fallback: Annual increases of no more than [FILL: 7]%.
- walk_away: Prices fully locked for several years, with no mechanism to adjust when third-party costs (e.g., cloud or AI model fees) rise sharply.
- why: Inference costs for AI features vary a lot; a multi-year price lock is a hidden loss.
- law: TW-27 (change of circumstances is only a last line of defence with a high threshold; don't rely on it)
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-CHG-01 · Changes to the terms and the service
- dimension: change control & scope creep (CHG)
- position: We may update the service and these terms; material changes that are adverse to the customer are notified 30 days before they take effect, and a customer who does not agree may terminate before the effective date and get back prepaid fees for the unused period.
- fallback: Material adverse changes do not apply to that customer during the current subscription term, only on renewal.
- walk_away: Every change requires the customer's written consent (the product can't evolve).
- why: In standard-form terms, a one-sided right to make changes is easily found clearly unfair (TW-02); **notice plus a right to exit** is the trade-off that lets it stand.
- law: TW-02
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Civil Code art. 247-1 (unfair standard terms void): look up UK UCTA 1977; US unconscionability doctrine; EU B2C Unfair Terms Directive.

### SUB-CONF-01 · Confidentiality
- dimension: confidentiality & trade secrets (CONF)
- position: Mutual confidentiality, lasting until 3 years after the contract ends; trade secrets stay confidential for as long as they still qualify as trade secrets.
- fallback: Extend to 5 years.
- walk_away: One-way confidentiality binding only us; or confidentiality with no time limit and no exclusions for public information or independent development.
- why: To be protected, a trade secret must be covered by "reasonable confidentiality measures", and the confidentiality clause itself is part of the evidence.
- law: TW-28
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-PUB-01 · Customer name and logo
- dimension: publicity, co-marketing, brand usage (PUB)
- position: We may list the customer's name and logo in our customer list and on our website.
- fallback: Requires the customer's prior written consent (email counts).
- walk_away: None (this one can be given up).
- why: Most business customers delete this clause; it isn't worth spending negotiating capital on.
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-FM-01 · Force majeure
- dimension: force majeure & business continuity (FM)
- position: Neither party is liable for natural disasters, war, government action, large-scale internet outages, or major outages of third-party infrastructure not caused by our fault; if this lasts more than 30 days, either party may terminate.
- fallback: Remove "third-party infrastructure", but keep natural disasters and large-scale internet outages.
- walk_away: We bear full responsibility for any outage of our cloud provider, with no SLA cap.
- why: A cloud outage is the "force majeure" a SaaS business is most likely to face, and the one customers most often argue doesn't count.
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-ASGN-01 · Assignment
- dimension: assignment & subcontracting (ASGN)
- position: We may transfer this contract in a merger, acquisition, transfer of business or group reorganisation by notifying the customer; the customer needs our consent to transfer. We may use sub-processors and subcontractors.
- fallback: Both parties need only give notice on a change of control; the customer may terminate if the contract is transferred to its direct competitor.
- walk_away: A change of control on our side requires the customer's consent. → R3 (affects fundraising and M&A)
- why: A contract that needs the customer's consent before the company can be acquired will be flagged as a risk in due diligence.
- law: TW-32
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-LAW-01 · Governing law and jurisdiction
- dimension: governing law & dispute resolution (LAW)
- position: Laws of the Republic of China (Taiwan); Taiwan Taipei District Court as the court of first instance.
- fallback: Arbitration in Taipei by the Chinese Arbitration Association, Taipei under its arbitration rules.
- walk_away: Foreign law, foreign courts, or arbitration outside Taiwan. → R4 (also triggers E3, which needs outside counsel)
- why: Where disputes are heard decides what litigation costs. If the other side has no assets in Taiwan, also assess whether a Taiwan judgment can be enforced where they are.
- law: TW-21 · TW-22
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Choice of forum/arbitration: Taiwan is not a party to the New York Convention; check enforcement where the counterparty holds assets.

---

## When selling to consumers (B2C)

This playbook assumes the customer is a business. If the subscriber is an individual consumer, the following change and must be handled separately:
- The Consumer Protection Act (消費者保護法) rules on standard-form contracts, including the review period and the voiding of unfavourable terms (TW-03);
- The 7-day right to cancel online subscriptions and its reasonable exceptions (TW-30);
- How auto-renewal and recurring charges are disclosed.

In these cases, handle it as `sell.subscription.negotiated` with `legal_role: consent`, or bring in outside counsel.

> **Jurisdiction swap:** Consumer subscriptions: look up the EU/UK 14-day withdrawal right with its digital-content exception (express consent + acknowledgement) and US state auto-renewal laws. For unfair consumer terms, look up the EU B2C Unfair Terms Directive.
