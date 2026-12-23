---
translation_of: zh-TW
file: playbook/outsourced-processing-buy
contract_type: Outsourced processing, subcontracted process steps
posture: buy
decision_type: buy.outsourced_processing
pack: manufacturing-tw@0.1.0
language: en
written_by: Claude (AI)
---

# Playbook: outsourced processing (buyer, the party ordering the work)

**When to use:** You hand one process step (plating, heat treatment, painting, injection moulding, CNC machining, assembly) to an outside processor, and usually hand over your own materials, moulds/tooling, and jigs and fixtures along with it.

**First, this is a work contract (承攬).** The processor completes a defined piece of work for you and you pay for it; that is a work contract under Civil Code art. 490 (TW-320). So repairs of defects, price reductions and the period for discovering defects all follow the work-contract rules; and **a paper work-contract document must bear stamp tax (印花稅) at 1 per thousand of the contract amount**. The Stamp Tax Act expressly lists "contracts for processing on behalf of others" (代理加工契據) as work-contract documents (TW-20).

**Second, the processor is your performance assistant.** If it is late or does a bad job, then as far as your customer is concerned, you are late or did a bad job (Civil Code art. 224, TW-314). So the terms of this contract should line up with `customer-po-sell.md` as far as possible.

**Every row is `state: template`.**

---

### OUT-SLA-01 · Delivery dates and delay
- dimension: service delivery (SLA, delivery dates)
- position: The delivery date is a firm deadline; late-delivery penalty per day of [FILL: 3] per thousand of the processing fee for that lot, capped at [FILL: 20]% of the processing fee for that lot; where the delay causes our customer to deduct from our invoices, the processor also reimburses the amount actually deducted, capped at [FILL: 3 times the processing fee for that lot].
- fallback: Agree only the penalty, capped at 20%.
- walk_away: The processor bears no liability for delay. → Gap table; consider a second processor
- why: The processing fee is usually a small part of the product's value, but losses from delay are calculated on the value of the whole product. The reimbursement clause brings the two a little closer together.
- law: TW-321 (Civil Code art. 502, delay under a work contract) · TW-309
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OUT-IP-01 · Materials, moulds/tooling and jigs and fixtures we hand over
- dimension: IP ownership (IP) · payment (PAY)
- position: Raw materials, semi-finished goods, moulds/tooling and jigs and fixtures we hand over always remain ours; the processor looks after them with the care of a prudent manager, labels them as our property, and may not use them for anyone else's products, pledge them as security or retain them; it returns them within [FILL: 5] working days when the contract ends or when we ask.
- fallback: If the processing fee is in dispute, the processor may retain materials directly connected to the disputed lot, but not moulds/tooling.
- walk_away: The processor may retain all our materials and moulds/tooling for any unpaid amount.
- why: The processor holds your materials and tooling, and its claim is connected to them, so it may claim a right of retention (留置權) under Civil Code art. 928 (TW-325). Once a set of moulds is held back, the whole production line stops; deal with this in the contract up front.
- law: TW-325
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OUT-REF-01 · Scrap allowance and stock counts
- dimension: refunds, clawbacks (REF)
- position: Agreed reasonable scrap allowance of [FILL: 2]%; anything above that the processor pays for at our cost. Reconciliation and stock count once every [FILL: quarter].
- fallback: Scrap allowance of 3%, stock count every six months.
- walk_away: No scrap allowance and no right to count stock.
- why: The materials are in someone else's hands. Without an agreed scrap allowance and stock counts, you can't tell where your materials went.
- law: —
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OUT-SLA-02 · Quality and defects
- dimension: SLA (quality)
- position: Processing quality follows our specifications and inspection standards; if there is a defect, the processor reworks or redoes it free of charge within [FILL: 3] working days and bears our extra inspection and freight costs. We may raise any defect found within [FILL: 12] months of delivery.
- fallback: Rework within 5 working days; the period for finding defects is the one year under Civil Code art. 498.
- walk_away: The processor bears no liability for defects, or only refunds the processing fee for that lot.
- why: If nothing is agreed, the party ordering the work can set a reasonable period for repair, and if that passes, repair it itself and claim the cost, or terminate or reduce the price; if the processor is at fault, it can also claim damages (Civil Code arts. 493–495). A defect found more than one year after delivery cannot be raised (Civil Code art. 498). Fit this to the warranty you give your customer.
- law: TW-320 · TW-321
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OUT-ASGN-01 · Further subcontracting
- dimension: assignment and subcontracting (ASGN)
- position: The processor may not subcontract further without our written consent.
- fallback: It may subcontract specific process steps, but must tell us the subcontractor's name in advance and is liable for the subcontractor's conduct as for its own.
- walk_away: It may subcontract freely without telling us.
- why: Your customer may require traceability for every process step (QA-CHG-01); if you don't know who is doing the work, you can't answer, and you can't manage confidentiality either.
- law: TW-314
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OUT-CONF-01 · Confidentiality of drawings and processes
- dimension: confidentiality (CONF)
- position: Drawings, process parameters and samples we provide may be used only for this contract; no reverse engineering; on termination, they are returned or destroyed with a certificate. Penalty for breach of [FILL: NT$ ____], without affecting other claims for damages.
- fallback: The penalty becomes a pre-agreed total of damages.
- walk_away: No confidentiality clause.
- why: To claim something as a trade secret, you must prove you took reasonable steps to keep it confidential (Trade Secrets Act art. 2). If you hand drawings to a processor with no confidentiality agreement, it becomes very hard to claim later that they were trade secrets. The Intellectual Property Office (TIPO)'s trade secret checklist for small and medium enterprises also lists confidentiality with outsourced vendors as a checkpoint (public model TIPO-02).
- law: TW-28 · public model: TIPO-01, TIPO-02
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OUT-EMP-01 · When the processor's people work on our premises
- dimension: employment liability pass-through (EMP)
- position: As a rule, the processor's staff work at its own premises. When they must enter our premises, handle it under EQP-EMP-01 in `equipment-buy.md` instead (risk assessment, notice of hazards, coordination organisation).
- fallback: —
- walk_away: The processor places people on our production line long term, taking orders from our shift supervisor and clocking in on our system.
- why: An arrangement like this may be found in law to be an employment relationship rather than a work contract (Ministry of Labor "Guidelines for Determining Employment Contracts", public model MOL-01); and the principal business is jointly liable with the contractor for compensation for occupational accidents (Occupational Safety and Health Act art. 25; Labor Standards Act arts. 62 and 63).
- law: TW-331 · TW-332 · TW-12
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OUT-TERM-01 · Termination by us before completion
- dimension: termination (TERM)
- position: We may terminate unfinished processing at any time in writing, paying only the processing fee for the completed part.
- fallback: We also reimburse the cost of dedicated materials the processor has already put in.
- walk_away: On termination we must pay the full processing fee.
- why: Under a work contract, the party ordering the work may terminate at any time before the work is complete, but must compensate the contractor for the resulting loss (Civil Code art. 511). Agreeing the scope of compensation is better than arguing about it afterwards.
- law: TW-321
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OUT-PAY-01 · Payment and stamp tax
- dimension: payment, tax (PAY)
- position: Each processed lot is paid [FILL: 60] days after month-end, once it passes our inspection. For a paper contract, each signing party affixes stamp tax stamps under the Stamp Tax Act.
- fallback: 30 days after month-end.
- walk_away: The full processing fee paid in advance before delivery.
- why: Payment is generally due when the work is delivered (Civil Code art. 505), so making payment conditional on passing inspection needs to be written down clearly. Stamp tax on work-contract documents is 1 per thousand of the amount, which is no small figure for a long-term processing contract; before deciding whether to sign on paper or electronically, it is best to check with your accountant first.
- law: TW-321 · TW-20
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Stamp tax on work-contract documents (1 per thousand under the Stamp Tax Act) is a Taiwan rule. Look up whether your jurisdiction charges any stamp duty or document tax on processing contracts, and whether signing electronically changes it.

---

*Drafted by AI. Not legal advice. Positions are suggested starting points and count only once someone with authority at the company approves them.*
