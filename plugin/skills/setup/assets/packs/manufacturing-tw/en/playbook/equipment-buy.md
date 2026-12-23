---
translation_of: zh-TW
file: playbook/equipment-buy
contract_type: Equipment purchase, installation, trial runs, maintenance
posture: buy
decision_type: buy.equipment / buy.onsite_work
pack: manufacturing-tw@0.1.0
language: en
written_by: Claude (AI)
---

# Playbook: equipment purchase, installation and maintenance (buyer)

**When to use:** Buying machines, production lines, moulds/tooling or automation equipment, including installation and trial runs; or hiring a vendor to come into the plant for maintenance, servicing or construction work.

**First, this is usually two contracts wrapped in one.** "Buying the machine" is a sale; "installation, trial run and tuning" is a work contract (承攬). The two have different rules on warranty for defects and different stamp tax (印花稅): a document for the sale of movable property pays a fixed amount per document, while a work-contract document pays 1 per thousand of the amount. The Ministry of Finance's tax-saving handbook even gives the example that splitting "purchase plus installation" into a sale contract and a separate installation contract reduces stamp tax (public model MOF-01).

**Second, the vendor's people work on your premises.** You are then the "principal business" (原事業單位) under the Occupational Safety and Health Act, and must carry out a risk assessment in advance and inform the contractor, and set up a coordination organisation when you work alongside each other (Occupational Safety and Health Act arts. 26 and 27, amended in 2025 and in force from 1 July 2026, TW-331). This is not something the contract can push onto the vendor.

**Every row is `state: template`.**

---

### EQP-SLA-01 · Specifications and performance guarantees
- dimension: service delivery (SLA)
- position: The specification lists measurable performance indicators such as throughput (UPH), yield, uptime and accuracy, which serve as the acceptance criteria; if they are not met, the vendor improves within [FILL: 30] days, and if they are still not met, we may return the equipment and terminate, or reduce the price in proportion to the shortfall.
- fallback: If a performance indicator is missed by no more than [FILL: 10]%, the price is reduced by [FILL: ratio], and we may not terminate.
- walk_away: Only "per the vendor's standard specification", with no measurable performance indicators at all.
- why: When you buy a machine, you are buying capacity. If performance isn't written into the contract, when problems come up you can only argue about "ordinary utility" (Civil Code art. 354).
- law: TW-318 · TW-319
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### EQP-PAY-01 · Payment milestones and retention
- dimension: payment (PAY)
- position: Deposit of [FILL: 30]%, [FILL: 30]% after factory acceptance testing (FAT), [FILL: 30]% after site acceptance testing (SAT), and the final [FILL: 10]% (retention) when the warranty ends or [FILL: 12] months after SAT.
- fallback: Retention of 5%, or replaced by a bank guarantee provided by the vendor.
- walk_away: Full payment before shipment.
- why: The Public Construction Commission (PCC)'s model contract for procurement of goods also holds the warranty deposit back from the final payment and returns it only when the warranty ends (public model PCC-01). Retention is your only leverage during the warranty period.
- law: public model: PCC-01
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### EQP-SLA-02 · Acceptance deadline
- dimension: SLA · change control (CHG)
- position: SAT takes place within [FILL: 30] days after the vendor gives notice that installation is complete; SAT is passed when a trial run of [FILL: 72 consecutive hours] meets the performance indicators. Days by which we delay acceptance do not count towards the vendor's delay.
- fallback: SAT deadline of 45 days.
- walk_away: The equipment counts as accepted when it arrives at the plant, or when we start using it.
- why: The acceptance deadline in government procurement is also 30 days (where there is no preliminary acceptance, Enforcement Rules of the Government Procurement Act art. 94), and days by which the agency itself delays acceptance do not count as the vendor's delay (public model PCC-01). It is only fair when both sides have deadlines.
- law: public model: PCC-01, PCC-02
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### EQP-REF-01 · Late delivery of equipment
- dimension: refunds, clawbacks, penalties (REF)
- position: Late-delivery penalty of 1 per thousand of the total contract price per day, capped at [FILL: 20]%.
- fallback: Capped at 10%.
- walk_away: The delivery date is "for reference only", with no liability for delay at all.
- why: These are the default figures in the PCC's model contracts (public model PCC-01, PCC-02). If a new production line arrives late, your delivery dates to customers slip too; see `delay-cascade.md`.
- law: TW-309 · public model: PCC-01, PCC-02
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### EQP-LIA-01 · Warranty and spare parts
- dimension: liability & indemnification (LIA)
- position: Warranty of [FILL: 12] months from the date SAT is passed; on-site response within [FILL: 48] hours during the warranty; spare parts and repair service available for at least [FILL: 7] years from delivery.
- fallback: Warranty of 12 months, on-site response within 72 hours; spare parts available for 5 years.
- walk_away: Warranty runs from the shipping date, with no on-site response time and no commitment to supply spare parts.
- why: Equipment is used for ten years. If parts are discontinued in year five, your only choice is to replace the whole machine.
- law: TW-319
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### EQP-IP-01 · Control software and remote access
- dimension: IP ownership (IP) · compliance (COMP)
- position: The licence to the software built into the equipment is perpetual, transfers with the equipment, and carries no annual fee; the vendor's remote access requires our consent each time, is limited to maintenance, and we keep the access logs.
- fallback: An annual software fee from year [FILL: 3], at an amount agreed in advance.
- walk_away: The software licence must be renewed every year, the vendor can lock the machine remotely, or the vendor can connect remotely at any time and take production data.
- why: If the equipment's control software is locked, the equipment is locked; and remote access can be a channel through which process parameters leak.
- law: TW-28
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### EQP-EMP-01 · Safety and health for work inside the plant
- dimension: employment liability pass-through (EMP)
- position: Before the vendor comes on site, we complete a risk assessment and inform the vendor in writing of the work environment, the hazards and the measures to take; the vendor signs for it and works in line with the assessment. When working alongside our staff, we hold coordination organisation meetings, appoint a person in charge of the workplace, and control entry of machinery and people. The vendor is responsible for its staff's safety and health training and insurance, and for its own subcontractors. High-risk work (hot work, work at height, confined spaces, electrical work, lifting) needs a permit in advance.
- fallback: — (this row sets out legal duties; there is no room to give ground)
- walk_away: The vendor refuses to sign for the hazard notice, refuses to join the coordination organisation, or asks us to take "full responsibility" for the safety of its staff. → S2
- why: A principal business that hands work to a contractor must carry out a risk assessment in advance and inform the contractor, and during the work make sure the contractor follows the assessment; when working alongside each other, it must set up a coordination organisation and control entry to the site (Occupational Safety and Health Act arts. 26 and 27). The principal business is jointly liable with the contractor for occupational accident compensation, and jointly liable for damages when a breach of the rules leads to an accident involving the contractor's workers (Occupational Safety and Health Act art. 25). This clause protects people, and the company too.
- law: TW-331 · TW-332 · public model: OSHA-01
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### EQP-PAY-02 · Seller keeping ownership
- dimension: PAY
- position: We do not accept a conditional sale; ownership passes on delivery of the equipment.
- fallback: For payment in instalments, we accept a conditional sale, but the vendor must cancel the registration within [FILL: 10] working days of full payment.
- walk_away: The vendor keeps ownership even after more than [FILL: 80]% has been paid, and can repossess the equipment for any late instalment.
- why: Once registered, a conditional sale can be enforced against third parties acting in good faith (Chattel Secured Transactions Act arts. 5 and 26); banks will also check this when you borrow.
- law: TW-326
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### EQP-COMP-01 · Export control on imported equipment
- dimension: compliance (COMP)
- position: The vendor is responsible for getting the export permit from the exporting country; if we must provide an end-use statement, we check that its contents are filled in truthfully.
- fallback: —
- walk_away: We are asked to guarantee that the equipment will never be moved or resold anywhere, and the vendor can shut it down remotely if we breach. → R4
- why: An end-use statement is your representation to the exporting country's government; getting it wrong has more serious consequences than a breach of contract.
- law: TW-335
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

---

*Drafted by AI. Not legal advice. Positions are suggested starting points and count only once someone with authority at the company approves them.*
