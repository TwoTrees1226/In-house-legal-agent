---
translation_of: zh-TW
file: playbook/contractor-dev-buy
contract_type: Outsourced development, freelancers, consultants
posture: buy
decision_type: buy.contractor
pack: saas-tw@0.1.0
language: en
---

# Playbook: Outsourced development and freelancers (buyer side)

**This is the playbook in this pack where Taiwan law is most "counter-intuitive."** Two defaults will bite when something goes wrong:

1. **Paying for the code does not mean the code is yours.** For a work completed by someone you commissioned and paid, if there is no agreement, the commissioned person is the author and also owns the economic rights; the commissioning party may only "use" it (TW-06). Many startups' first product version was written by contractors, and they only discover during fundraising due diligence that there is no document transferring the rights.
2. **Calling it "outsourcing" does not make it outsourcing.** If the company sets working hours, requires clocking in, directly directs and supervises, and folds the person into its organisation, labour law may treat it as employment (TW-12), and labour insurance, national health insurance, labour pension contributions, and severance pay all come back.

**Every row is `state: template`.**

---

### CTR-IP-01 · Copyright ownership
- dimension: IP
- position: Agree that **the company is the author**, and the economic rights vest in the company on completion; the commissioned person will not exercise moral rights against the company or anyone the company licenses.
- fallback: The commissioned person is the author, but assigns all economic rights to the company and undertakes not to exercise moral rights.
- walk_away: No agreement on ownership at all; or it only says "deliverables belong to Party A" without covering source code, documentation, and design files. → R2 (for us, this means we do not get the rights)
- why: Without this clause, legal ownership of the whole product is empty.
- law: TW-06 · TW-07 (employees are separately governed by Copyright Act (著作權法) art. 11)
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** The Taiwan default under Copyright Act art. 12 gives the commissioned person the rights unless agreed otherwise. Look up the local rule instead: US work-made-for-hire covers employees and only nine commissioned categories, so software from contractors needs a written assignment; under UK CDPA s.11 the author owns commissioned works; for moral rights, the UK allows waiver, while Taiwan uses a covenant not to exercise.

### CTR-IP-02 · Pre-existing tools and open-source components
- dimension: IP · COMP
- position: If the commissioned person uses their own pre-existing code or third-party components, these must be listed in advance; pre-existing code is licensed to the company perpetually, free of charge, and sublicensably; open-source components must have their licence terms listed, and [FILL: GPL, AGPL, etc.] strong copyleft licences may not be used in the product core.
- fallback: Provide a software bill of materials (SBOM) on delivery.
- walk_away: Deliverables contain undisclosed strong copyleft open-source components.
- why: A single AGPL component may require the source code of the whole product to be made public.
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CTR-EMP-01 · Contractor or employee
- dimension: EMP
- position: Agree that the purpose is to complete a specific piece of work, with payment by result or milestone; the commissioned person decides their own working hours, place, and methods, and supplies their own equipment; the company only accepts the results and does not track attendance, set shifts, or run performance reviews.
- fallback: For long-term, full-time "outsourcing," sign a fixed-term or open-ended employment contract instead.
- walk_away: In practice the person clocks in every day, is directed by a manager, and uses a company job title, but signs an outsourcing contract.
- why: The test looks at **how it actually works**, not at the contract's title. However much the contract reads like a contract for work, if in practice the person looks like an employee, they are an employee.
- law: TW-12
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Taiwan applies a subordination test (TW-12). Look up the local test instead: US tests vary by state (e.g., California ABC test) and IRS; UK employment status and IR35.

### CTR-CONF-01 · Confidentiality and information security
- dimension: CONF
- position: Confidentiality until 3 years after the contract ends, with trade secrets kept confidential indefinitely; source code, credentials, and customer data may not be stored in personal cloud accounts or on personal devices; on completion, return and delete them and provide confirmation.
- fallback: —
- walk_away: Contractors can access the production environment and customer data, but there are no confidentiality or security clauses.
- why: The "reasonable steps to keep secret" required for trade secrets include binding contractors (TW-28).
- law: TW-28
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CTR-PD-01 · When personal data is involved
- dimension: COMP
- position: If contractors will have access to customer or employee personal data, sign separate personal data processing terms: scope, security measures, no further sub-entrustment, breach notice, deletion on completion. Grant access on a least-privilege basis.
- fallback: —
- walk_away: Contractors access the production database through a shared account.
- why: We are the entrusting party and have a legal duty to supervise the entrusted party (TW-14); this is also part of our DPA with customers.
- law: TW-14
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** The duty to supervise comes from the Personal Data Protection Act (個人資料保護法, PDPA). Look up the local processor rules instead: GDPR Art. 28; US state privacy laws (CCPA/CPRA service-provider terms).

### CTR-ACC-01 · Acceptance and warranty
- dimension: SLA · CHG
- position: Delivery by milestone, with acceptance within [FILL: 10] business days; defects found within [FILL: 90] days of delivery are fixed free of charge.
- fallback: 60-day warranty.
- walk_away: Delivery is deemed acceptance, with no warranty.
- why: Under the Civil Code a contractor is liable for defects (TW-33), but writing down the period and the method is more useful than citing the statute.
- law: TW-33
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CTR-CHG-01 · Scope changes
- dimension: CHG
- position: Scope changes must be confirmed in writing (including by email), stating the effect on fees and timeline.
- fallback: —
- walk_away: Features keep being added verbally or by LINE message, and in the end each side tells a different story about the fees.
- why: A contract does not need to be in writing to be formed (TW-23); a single "OK, let's do it that way" in LINE may be an addition to the scope.
- law: TW-23
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** In Taiwan, mutual agreement alone forms a contract (Civil Code (民法) art. 153). Look up the local formation rules instead: offer, acceptance, consideration; some contracts need writing.

### CTR-TERM-01 · Early termination
- dimension: TERM
- position: The company may terminate at any time by written notice, pay pro rata for the completed part, and obtain all rights in the completed part.
- fallback: —
- walk_away: The full fee is payable on termination.
- why: In a contract for work, the commissioning party may already terminate before completion, but must compensate the contractor's losses (TW-11); agreeing the calculation method in advance avoids disputes.
- law: TW-11
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** The statutory right to terminate before completion (Civil Code art. 511) is civil-law specific; in common law there is termination for convenience only if agreed. Look up the local termination rules instead.

### CTR-SUB-01 · Subcontracting
- dimension: ASGN
- position: No subcontracting without written consent.
- fallback: Consent to subcontracting to named persons; the commissioned person is responsible for their conduct and ensures the ownership clause extends to them.
- walk_away: The commissioned person may subcontract freely, and the subcontractor has not signed a rights transfer.
- why: Code written by a subcontractor belongs to the subcontractor; the rights do not flow to us automatically.
- law: TW-06
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** This relies on the Taiwan default under Copyright Act art. 12. Look up the local rule instead: US work-made-for-hire covers employees and only nine commissioned categories, so software from contractors needs a written assignment; under UK CDPA s.11 the author owns commissioned works.

### CTR-LIA-01 · Liability
- dimension: LIA
- position: Individual workers: liability capped at the total fee for the engagement, except for intent or gross negligence, breach of confidentiality, and infringement of third parties' IP.
- fallback: —
- walk_away: Asking an individual worker to take unlimited liability (it will never be paid out, and it only makes good people turn down the work).
- why: Setting excessive liability for an individual cannot actually be collected; it only delays signing.
- law: TW-01
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CTR-PAY-01 · Payment, withholding, and stamp tax
- dimension: PAY
- position: Pay by milestone; when paying an individual, have finance handle withholding and the supplementary National Health Insurance (NHI) premium according to the income category [VERIFY: current withholding rate and premium rate]; for a paper contract for work, affix revenue stamps as required by law; whether electronic signing avoids stamp tax is unresolved (TW-20), so ask your accountant.
- fallback: —
- walk_away: —
- why: Withholding is a legal duty of the payer; if it is missed, it is the company that is liable.
- law: TW-20
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Stamp tax under the Stamp Tax Act (印花稅法) is Taiwan-specific; most jurisdictions have none for ordinary commercial contracts. The withholding rate and the supplementary NHI premium are also Taiwan-specific; look up local withholding rules instead.

### CTR-NS-01 · Non-solicitation and non-compete
- dimension: KEY
- position: During the contract and for [FILL: 12] months after it ends, no soliciting the company's employees.
- fallback: —
- walk_away: A broad post-contract non-compete on an individual worker, with no compensation.
- why: Post-employment non-competes for employees have statutory requirements and a compensation requirement (TW-13); although these do not apply directly to contractors, an excessive restriction may still be found grossly unfair.
- law: TW-13 · TW-02
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** The Taiwan requirements come from the Labor Standards Act (勞動基準法) art. 9-1. Look up the local rule instead: US state law varies (California generally void); UK restraint-of-trade reasonableness test.
