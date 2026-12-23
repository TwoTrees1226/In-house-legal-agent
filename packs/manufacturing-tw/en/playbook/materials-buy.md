---
translation_of: zh-TW
file: playbook/materials-buy
contract_type: Buying raw materials and components
posture: buy
decision_type: buy.materials.po / buy.materials.framework
pack: manufacturing-tw@0.1.0
language: en
written_by: Claude (AI)
---

# Playbook: buying raw materials and components (buyer)

**When to use:** You buy raw materials, components or packaging from a supplier. A one-off purchase uses our own purchase order (`buy.materials.po`); an annual contract, a minimum purchase quantity, or a case where you must use the supplier's terms goes through `buy.materials.framework`.

**First: the terms of this contract should line up with the terms on which you sell to your customer.** Of the delivery dates, quality terms and claim periods you accepted under `customer-po-sell.md`, how much can you pass on here? See the gap table in `policies/delay-cascade.md`.

**One more thing:** The terms of large raw material producers (steel mills, petrochemical companies, chip distributors) usually can't be negotiated. When they can't, the aim is not to change the terms but to **know where the gaps are**, and then cover them by operational means (dual sourcing, safety stock, quotations).

**Every row is `state: template`.**

---

### MAT-TYPE-01 · Our purchase order terms
- dimension: change control (CHG)
- position: Our purchasing conditions are printed on the back of the PO and state: "Any term in the supplier's quotation or order acknowledgement that conflicts with these conditions has no effect unless we agree to it in writing"; the supplier accepts by shipping or by sending an acknowledgement.
- fallback: The annual contract takes precedence, and the PO only records quantity, price and delivery date.
- walk_away: The supplier's conditions of sale take full precedence and exclude any delivery commitment and warranty for defects. → Correct under R4 or record the acceptance
- why: The battle of the forms (Civil Code art. 160(2)) works the same way on the buyer's side: whichever version is last "performed" wins.
- law: TW-302 · TW-303
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### MAT-SLA-01 · Confirming the delivery date
- dimension: service delivery (SLA, delivery dates)
- position: The supplier confirms the delivery date in writing within [FILL: 2] working days of receiving the PO; once confirmed, the delivery date is a firm deadline.
- fallback: The confirmed delivery date is "planned", but if it slips by more than [FILL: 5] working days, we may cancel that shipment at no cost.
- walk_away: The delivery date is "for reference only", there is no duty to confirm it, and this is a critical part on the S1 gap table. → Add it to the gap table and let the general manager decide whether to accept the risk or change source
- why: This is figure A in Tool 1 of `delay-cascade.md`. Without written confirmation, the delivery date you give your customer has nothing behind it.
- law: TW-311
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### MAT-REF-01 · Liability for delay
- dimension: refunds, clawbacks, penalties (REF)
- position: Late-delivery penalty per day of [FILL: 2] per thousand of the value of the late parts, capped at [FILL: 10]%; **in addition**, where the supplier's delay causes our customer to deduct from our invoices or charge us line-stop charges, the supplier reimburses us the amount actually deducted, capped at [FILL: 3 times the value of that shipment of parts].
- fallback: Agree only the penalty; or agree only reimbursement of what our customer deducted, capped at the value of that shipment of parts.
- walk_away: For critical parts, the supplier bears no liability for delay at all and has no duty to notify us of delays. → Gap table
- why: Line it up with downstream. Some of what your customer charges you should be shareable with your upstream supplier; this is the right-hand column of Tool 3.
- law: TW-309 · TW-312 · TW-315
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### MAT-FM-01 · Notice of delay and allocation
- dimension: force majeure (FM)
- position: When the supplier learns of a possible delay or allocation, it gives written notice within [FILL: 2] working days of the cause, the quantity affected and the new delivery date; if it fails to notify, it may not claim force majeure. In an allocation, our share may not be lower than our average share of purchases over the past [FILL: 6] months.
- fallback: Notice within 5 working days; "fair allocation" when supply is allocated.
- walk_away: Force majeure includes "raw material shortages" and "delays by the supplier's suppliers", and there is no duty to notify.
- why: Your supplier's notice period must be shorter than your notice period to your customer; the days in between are your time to switch suppliers or reschedule (Tool 4).
- law: TW-311
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### MAT-SLA-02 · Incoming inspection period and hidden defects
- dimension: SLA (quality)
- position: We complete incoming inspection within [FILL: 30] days of receiving the goods; for defects an ordinary inspection could not find, notice within [FILL: 10] working days of finding them is enough, up to [FILL: 24] months after delivery.
- fallback: Inspection period of 15 days; hidden-defect period of 12 months.
- walk_away: The supplier insists that receipt counts as acceptance, and excludes liability for hidden defects.
- why: Civil Code art. 356 requires "prompt inspection". Your inspection period should fit the warranty you give your customer: if your customer can claim against you after 12 months, but you can only claim against your supplier within 7 days of receipt, the gap in between is yours to carry.
- law: TW-318 · TW-319
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** The prompt-inspection rule is Taiwan's Civil Code art. 356. Look up the local equivalent (for example UCC § 2-607(3) in the US, or CISG arts. 38 and 39 for international purchases) before setting the inspection and hidden-defect periods.

### MAT-CHG-01 · Supplier change notification (PCN)
- dimension: change control (CHG)
- position: The supplier gives written notice [FILL: 90] days before changing raw materials, formulation, process or production site, and may ship changed parts only after we agree in writing.
- fallback: Notice 60 days in advance; major changes need consent, other changes only notice.
- walk_away: The supplier may make changes without notice.
- why: You owe your customer change notification under QA-CHG-01. If your supplier quietly switches materials, you are in breach towards your customer.
- law: —
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### MAT-COMP-01 · Compliance documents
- dimension: compliance (COMP)
- position: The supplier provides RoHS, REACH, conflict minerals, certificate of analysis (CoA) and similar documents with each shipment or each year, and warrants that their contents are true; if false documents lead to us being fined or to a claim from our customer, the supplier is liable.
- fallback: Provides the documents, but warrants them only "to the best of its knowledge".
- walk_away: Provides no compliance documents at all. → Your QA-COMP-01 to your customer then has nothing behind it
- why: Every declaration you give downstream must be backed by documents from upstream.
- law: —
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### MAT-TERM-01 · Minimum purchase quantity and cancellation
- dimension: termination (TERM)
- position: No minimum purchase commitment; a PO already placed can be cancelled or postponed at no cost up to [FILL: 30] days before the delivery date.
- fallback: Commit to [FILL: 70]% of the annual purchase volume, reduced in the same proportion if customers cancel orders; NCNR parts are marked in advance.
- walk_away: A minimum purchase commitment of more than 12 months or above [FILL: amount], with no matching forecast commitment from the customer side. → R3, S1
- why: Your commitment upstream should match your customer's commitment to you (Tool 5). If it doesn't, you alone are betting on your customer's demand.
- law: —
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### MAT-PRICE-01 · Price validity
- dimension: price adjustment (PRICE)
- position: Unit prices fixed for [FILL: 6] months; after that, adjusted by an index both sides agree, only for the part above [FILL: 5]%.
- fallback: Prices renegotiated each quarter; increases need 30 days' notice, and POs placed before the notice stay at the old price.
- walk_away: The supplier can raise prices at any time, including on confirmed POs.
- why: Use the same index and the same threshold as your CPO-PRICE-01 with your customer, so that raw material increases can be adjusted on both sides together.
- law: TW-27 · public model: PCC-01
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### MAT-PAY-01 · Retention of title
- dimension: payment (PAY)
- position: We do not accept the supplier keeping ownership until the price is paid in full.
- fallback: Accepted, but only for raw materials not yet put into production, and without affecting our normal processing and sale.
- walk_away: Retention of title extends to finished goods after processing, and has been registered under the Chattel Secured Transactions Act.
- why: Once registered, a conditional sale can be enforced against third parties acting in good faith (Chattel Secured Transactions Act arts. 5 and 26). If the supplier claims ownership of your finished goods, your deliveries to your customer get stuck.
- law: TW-326
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

---

*Drafted by AI. Not legal advice. Positions are suggested starting points and count only once someone with authority at the company approves them.*
