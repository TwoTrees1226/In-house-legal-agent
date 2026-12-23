---
translation_of: zh-TW
file: playbook/vendor-saas-buy
contract_type: Buying SaaS tools, software licences, cloud services
posture: buy
decision_type: buy.saas / buy.cloud_infra
pack: saas-tw@0.1.0
language: en
---

# Playbook: Buying SaaS and cloud (buyer side)

**The reality first:** most cloud tools' terms cannot be negotiated. So the point of this playbook is not "how to change the terms" but three things:

1. **Whose personal data will this tool touch?** If it touches customers' personal data, we are the entrusting party and have a duty to supervise (TW-14).
2. **How do we leave?** Renewal date, export method, price changes.
3. **How deeply do we depend on it?** If it goes down, will we breach our SLA to customers too?

Only where terms can be negotiated (larger amounts, local vendors, enterprise plans) do you go through the rows one by one.

**Every row is `state: template`.**

---

### VND-DATA-01 · Will this tool process customers' personal data?
- dimension: COMP
- position: For any tool that will process customers' personal data, obtain the vendor's DPA or data processing terms before signing, and add the vendor to the sub-processor list we publish to customers.
- fallback: Where the vendor has only a standard online DPA, confirm it covers: scope of processing, security measures, sub-processors, breach notice, and deletion after termination.
- walk_away: No data processing terms at all, yet customers' personal data will be put into it.
- why: We have promised customers a DPA (`dpa-processor.md`), and every tool we buy must be able to support those promises. This is the most important row in the buyer playbook.
- law: TW-14
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** The duty to supervise processors comes from the Personal Data Protection Act (個人資料保護法, PDPA). Look up the local processor rules instead: GDPR Art. 28; US state privacy laws (CCPA/CPRA service-provider terms).

### VND-AI-01 · AI tools and our data
- dimension: IP · COMP
- position: The vendor may not train its models on our data or our customers' data; rights in the output belong to us.
- fallback: Use the enterprise plan's "not used for training by default" setting, and keep a screenshot of the setting and the version of the terms at that time.
- walk_away: The terms let the vendor train models on our input, and we are going to input customer data or source code. → R2
- why: One employee pasting customer data into a free AI tool may breach our DPA with customers. This is also a key point in the internal guidance.
- law: TW-18
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### VND-TERM-01 · Auto-renewal
- dimension: TERM
- position: Annual contracts can be allowed to lapse; **on the day you sign, put the "notice of non-renewal deadline" in the calendar** and name an owner.
- fallback: Accept auto-renewal, but with a notice period of no more than 30 days.
- walk_away: Auto-renewal of more than 1 year with no chance to exit. → R3
- why: A notice period is missed on the day the contract "starts," not on the day it expires.
- law: TW-25
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### VND-EXIT-01 · Exit and data export
- dimension: TERM
- position: Data can be exported for at least 30 days after termination, in a common format.
- fallback: Confirm the export function is available at any time during the subscription, and actually run an export once a quarter.
- walk_away: A core system (for example billing or the customer database) has no way to export at all.
- why: A tool you cannot replace gives you no bargaining power at renewal.
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### VND-PRICE-01 · Price changes
- dimension: PRICE
- position: Renewal price increases capped at [FILL: 7]%, or 60 days' advance notice.
- fallback: Lock the first-term price; negotiate the renewal price separately.
- walk_away: The vendor may change the price unilaterally at any time during the term.
- why: With usage-based cloud and AI services, the bill can double within a month; set up usage alerts.
- law: TW-02
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### VND-LIA-01 · The vendor's liability cap
- dimension: LIA
- position: Accept a vendor cap of 12 months' fees; but liability for data breaches and breach of confidentiality should have a higher cap.
- fallback: Accept the vendor's standard terms, and write in the acceptance record that "if the vendor has a data breach, our liability to customers may be higher than the vendor's liability to us."
- walk_away: The vendor excludes all liability (including for intent or gross negligence).
- why: The gap between our liability cap to customers and the vendor's cap to us is risk we absorb ourselves. It does not have to be eliminated, but you need to know how big it is.
- law: TW-01
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** In Taiwan, liability for intent or gross negligence cannot be excluded in advance (Civil Code (民法) art. 222). Look up the local rule instead: UK UCTA 1977 reasonableness for standard terms; many US states refuse exclusions of gross negligence/wilful misconduct.

### VND-SLA-01 · Critical dependencies
- dimension: SLA · FM
- position: For services that support our SLA to customers (hosting, database, authentication, email delivery), their SLA must not be lower than what we promise customers.
- fallback: Have a fallback plan or multi-region deployment, recorded in the business continuity plan.
- walk_away: We promise customers 99.9%, while a single critical dependency promises only 99.5% with no fallback.
- why: The upstream SLA is the ceiling on our SLA.
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### VND-LAW-01 · Foreign governing law
- dimension: LAW
- position: Amount ≤ the buy-side X, non-negotiable standard terms: apply the buy-side adjustment in `reserved.md` R4; a single X1 acceptance record is enough.
- fallback: Larger amounts: ask for Taiwan law, or at least Taiwan jurisdiction; if the vendor refuses, the CEO decides under R4.
- walk_away: —
- why: Escalating every international cloud tool to the CEO is the fastest way to get the authority matrix bypassed.
- law: TW-21 · TW-22
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Replace "Taiwan law, or at least Taiwan jurisdiction" with your home law and courts. Look up the local choice-of-law and forum rules (EU Rome I); note that Taiwan is not a party to the New York Convention.

### VND-ACCT-01 · Accounts and payment
- dimension: PAY
- position: Register in the company's name, with a company email address and a company card; at least two administrators.
- fallback: —
- walk_away: An employee registers a core company tool with a personal email address or personal card.
- why: When the employee leaves, the account and the data leave with them. The moment someone clicks "I agree," the company has entered into a contract (TW-23).
- law: TW-23 · TW-24
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —
