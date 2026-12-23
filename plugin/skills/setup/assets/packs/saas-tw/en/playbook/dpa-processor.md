---
translation_of: zh-TW
file: playbook/dpa-processor
contract_type: Personal data processing agreement (DPA), with us as the processor
posture: sell
decision_type: sell.dpa
pack: saas-tw@0.1.0
language: en
---

# Playbook: personal data processing agreement (we are the processor)

**When to use:** The customer puts the personal data of its employees, members or consumers into our system and asks us to sign a DPA or add personal data clauses to the contract.

**The framework under Taiwan law:** The Personal Data Protection Act (個人資料保護法, PDPA) provides that a party entrusted with processing personal data is, within the scope of the entrustment, "treated as the entrusting agency"; the entrusting party, in turn, has a duty to **supervise** the processor, and the items it must supervise are listed in the Enforcement Rules of the PDPA (個資法施行細則) (TW-14). So the customer's DPA is not the customer being difficult; it is the customer meeting its own legal obligations. Our strategy: **go along with every item the law requires, and negotiate only what goes beyond it.**

> **Jurisdiction swap:** PDPA art. 4 and Enforcement Rules art. 8 (processor terms): look up GDPR Art. 28(3), which has a mandatory list of processor terms, and US state privacy laws (e.g., CCPA/CPRA service-provider contract terms).

Each row below matches one supervision item in the Enforcement Rules, in the same order, so it is easy to compare against the customer's DPA clause by clause.

**Every row is `state: template`.**

---

### DPA-SCOPE-01 · Scope, categories, specific purpose and duration of processing
- dimension: COMP
- position: Set out in a schedule: categories of personal data, categories of data subjects, specific purpose (providing this service), method of processing, and duration (the subscription term plus the post-termination export period).
- fallback: Fill in the customer's format, but the content reflects the actual service.
- walk_away: The scope is written as "all processing instructed by the Customer", with no schedule.
- why: If the scope is unclear, any later use can be claimed to be outside the scope of the entrustment.
- law: TW-14
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** PDPA art. 4 and Enforcement Rules art. 8 (processor terms): look up GDPR Art. 28(3)'s mandatory list of processor terms and US state privacy laws (e.g., CCPA/CPRA service-provider contract terms).

### DPA-INS-01 · Processing on instructions
- dimension: COMP
- position: We process only on the customer's written instructions (including instructions given through the service settings); if an instruction is unlawful, we notify the customer and may suspend carrying it out.
- fallback: —
- walk_away: We must process on any oral instruction from the customer and may not refuse unlawful instructions.
- why: A processor that goes beyond its instructions becomes a party collecting and using the data on its own account, and bears the liability itself.
- law: TW-14
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** PDPA art. 4 and Enforcement Rules art. 8 (processor terms): look up GDPR Art. 28(3)'s mandatory list of processor terms and US state privacy laws (e.g., CCPA/CPRA service-provider contract terms).

### DPA-SEC-01 · Security measures
- dimension: COMP
- position: Carried out under our published security measures document, keeping protection at a level no lower than at signing.
- fallback: Attach the customer's security requirements as a schedule, but commit only to items we **already meet**; list the rest as an improvement plan with a timeline.
- walk_away: Committing to comply with the customer's security standards as amended from time to time (R3), or stating that we hold certifications we haven't obtained (S2).
- why: The PDPA requires "appropriate" security measures (TW-16), not every item on the customer's list.
- law: TW-16
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### DPA-SUB-01 · Sub-processing (sub-processors)
- dimension: assignment & subcontracting (ASGN)
- position: The customer gives general consent to our use of the sub-processors on our published list (e.g., cloud hosting providers); we give 30 days' notice before adding or replacing one, and if the customer objects on reasonable grounds and it can't be resolved, the customer may terminate the affected service and get back prepaid fees.
- fallback: Extend the notice period to 45 days.
- walk_away: Every sub-processor needs separate prior written consent (a cloud architecture can't work that way).
- why: The Enforcement Rules require the agreement to address "sub-processors"; a list plus notice plus an exit right is how we address them.
- law: TW-14
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** PDPA art. 4 and Enforcement Rules art. 8 (processor terms): look up GDPR Art. 28(3)'s mandatory list of processor terms and US state privacy laws (e.g., CCPA/CPRA service-provider contract terms).

### DPA-BRE-01 · Notice and remediation of breaches
- dimension: COMP
- position: After learning that personal data has been stolen, altered, damaged, destroyed or disclosed, we notify the customer **without undue delay**, and no later than [FILL: 48] hours after confirmation, giving the facts known at the time, the scope of impact and remedial measures, with ongoing updates afterwards.
- fallback: Initial notice within 24 hours after confirmation.
- walk_away: Notice within a few hours of a "suspected" incident, with a full forensic report; or we bear all handling costs after notice, with no cap. → S2, R1
- why: The 2025 amendment to the PDPA added a breach-notification duty (TW-17), and the customer has its own deadline for notifying data subjects, so it will ask us to move faster. Commit to a number the team **can meet in the middle of the night**.
- law: TW-17 [VERIFY: effective date and implementing regulations] · TW-14
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Breach notice (TW-17): GDPR Art. 33 requires the controller to notify the supervisory authority within 72 hours, so customers will ask processors for faster notice.

### DPA-RES-01 · Matters on which the customer reserves instructions
- dimension: COMP
- position: Matters on which the customer reserves instructions (e.g., no transfers to certain regions, certain fields must be encrypted) are listed in a schedule.
- fallback: —
- walk_away: Reserved matters written as a catch-all "other matters the Customer considers necessary".
- why: This is one of the supervision items in the Enforcement Rules; writing it out clearly is what creates a boundary.
- law: TW-14
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** PDPA art. 4 and Enforcement Rules art. 8 (processor terms): look up GDPR Art. 28(3)'s mandatory list of processor terms and US state privacy laws (e.g., CCPA/CPRA service-provider contract terms).

### DPA-RET-01 · Return and deletion after termination
- dimension: TERM
- position: Same as `SUB-TERM-02`: 30-day export period, deletion when it ends, backups overwritten on their cycle.
- fallback: Issue a deletion certificate.
- walk_away: Promising to delete all backups immediately.
- why: The Enforcement Rules expressly list the return and deletion of personal data carriers after the entrustment ends.
- law: TW-14 · TW-18
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** PDPA art. 4 and Enforcement Rules art. 8 (processor terms): look up GDPR Art. 28(3)'s mandatory list of processor terms and US state privacy laws (e.g., CCPA/CPRA service-provider contract terms).

### DPA-AUD-01 · Supervision and audit
- dimension: AUD
- position: Once a year, by questionnaire and documentation; where the customer is legally required to supervise, we cooperate reasonably.
- fallback: The same on-site audit conditions as `CPP-AUD-01`.
- walk_away: On-site audits without notice and with no limit on how often. → S2
- why: The customer has a duty to supervise; we should give it a way to "carry out supervision", not unlimited audit rights.
- law: TW-14
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** PDPA art. 4 and Enforcement Rules art. 8 (processor terms): look up GDPR Art. 28(3)'s mandatory list of processor terms and US state privacy laws (e.g., CCPA/CPRA service-provider contract terms).

### DPA-XB-01 · Data location and cross-border transfers
- dimension: COMP
- position: Data is stored in [FILL: cloud region]; we give prior notice before changing the storage region; we comply with transfer restrictions imposed by the competent authorities under the PDPA.
- fallback: Commit that primary data is stored in the designated region, but support and operations access may come from other regions, which are listed.
- walk_away: Committing that data will never leave Taiwan when our actual architecture can't deliver that. → R2
- why: Taiwan currently has no general permit system for cross-border transfers, but regulators of specific industries can restrict them (TW-15). A localisation promise we can't keep is a clause we are certain to breach.
- law: TW-15
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** PDPA art. 21 cross-border: look up GDPR Chapter V transfer mechanisms (adequacy, SCCs).

### DPA-DSR-01 · Helping data subjects exercise their rights
- dimension: COMP
- position: Through service features or reasonable assistance, we help the customer respond to data subjects' requests for access, correction, deletion and so on; large volumes of assistance beyond the service features may be charged separately.
- fallback: Free up to a set number of requests.
- walk_away: We respond to data subjects directly.
- why: It is the customer who is responsible to data subjects; responding directly may go beyond our authority.
- law: TW-14 · TW-18
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** PDPA art. 4 and Enforcement Rules art. 8 (processor terms): look up GDPR Art. 28(3)'s mandatory list of processor terms and US state privacy laws (e.g., CCPA/CPRA service-provider contract terms).

### DPA-LIA-01 · Liability
- dimension: LIA
- position: Liability under the DPA is subject to the main contract's liability cap (including the multiple-based cap for data breaches, if any).
- fallback: A separate cap for DPA liability, at [FILL: 3] times 12 months' fees.
- walk_away: DPA liability that is separate and uncapped. → R1
- why: Customers often hide uncapped liability in the DPA, because sales only reads the main contract.
- law: TW-01
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Civil Code (民法) art. 222 (no advance exclusion of intent/gross negligence): common law generally allows excluding negligence if clear; UK B2B standard terms face the UCTA 1977 reasonableness test; many US states refuse to enforce exclusions of gross negligence or wilful misconduct. Keep the carve-out as market practice.

### DPA-SENS-01 · Sensitive personal data
- dimension: COMP
- position: The customer may not upload sensitive personal data such as medical records, medical care, genetic data, sex life, health examinations or criminal records, unless separately agreed in writing.
- fallback: —
- walk_away: The customer expects to upload large amounts of sensitive personal data, but the contract hasn't adjusted the measures and liability. → R2
- why: Sensitive personal data may in principle not be collected, processed or used, and the exceptions are strict (PDPA art. 6).
- law: TW-18
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** PDPA art. 6 sensitive data: look up GDPR Art. 9 special categories.
