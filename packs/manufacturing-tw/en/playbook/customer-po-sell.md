---
translation_of: zh-TW
file: playbook/customer-po-sell
contract_type: Customer purchase orders, general purchasing conditions, framework supply agreements
posture: sell
decision_type: sell.customer_terms
pack: manufacturing-tw@0.1.0
language: en
written_by: Claude (AI)
---

# Playbook: customer purchase orders and framework supply agreements (seller)

**When to use:** The customer sends a purchase order (PO) with "General Purchasing Conditions" printed on the back or behind a link; or the customer asks you to sign a "supplier agreement", "framework agreement" or "annual supply agreement". These are the documents small and mid-sized manufacturers sign most often and read least.

**First, work out whose terms count.** You send a quotation, the customer replies with a PO, and the two sets of terms differ. Under Civil Code art. 160(2), an acceptance that changes the offer counts as a rejection of the original offer and a new offer (TW-302); after that, whoever "performs" first has often, in effect, accepted the other side's version (Civil Code art. 161, TW-303). **When you ship, you may have accepted every term on the back of the customer's PO.** So:

- Write on your quotation: "This quotation is subject to our conditions of sale. Any term in your purchase order that conflicts with these conditions has no effect unless we agree to it in writing."
- When you receive a PO, reply with an **order acknowledgement** that confirms the delivery date and terms. Don't just ship in silence.
- For large, long-term customers, sign a framework agreement and end the battle of the forms once and for all.

**Every row is `state: template`.**

---

### CPO-TYPE-01 · Order of precedence (negotiate this first)
- dimension: change control (CHG)
- position: "This framework agreement, and any quality agreement and specifications signed by both parties, take precedence over the terms on the back of a purchase order and over the Buyer's general purchasing conditions."
- fallback: The framework agreement prevails only on four matters: the liability cap, late-delivery penalties, IP, and payment terms.
- walk_away: The terms on the back of the PO take full precedence and the framework agreement is for reference only. → Go back to clause-by-clause review; this usually triggers R1 and S1
- why: One order-of-precedence clause can block the dozens of printed terms on the back of every PO in one go.
- law: TW-302 · TW-303
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### CPO-SLA-01 · Nature of the delivery date
- dimension: service delivery (SLA, delivery dates)
- position: The delivery date is the date we give in our **order acknowledgement**; if the customer changes the quantity, specification, drawings or delivery date, we may give a new delivery date.
- fallback: The delivery date on the PO counts as confirmed if we raise no objection within [FILL: 3] working days; if we object, our reply governs.
- walk_away: The customer sets the delivery date alone, we cannot object, and the contract says the purpose cannot be achieved unless delivery is made by a fixed time (a "fixed-date obligation", 定期行為). → S1
- why: A delivery date is something you "confirm", not something you are "assigned". If it is agreed as a fixed-date obligation, a one-day delay lets the customer terminate straight away without first giving you notice to perform (Civil Code art. 255).
- law: TW-311 · TW-313
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### CPO-REF-01 · Late-delivery penalty
- dimension: refunds, clawbacks, penalties (REF)
- position: 1 per thousand per day of the value of the **late items**, capped in total at 10% of the value of those late items; the penalty is a pre-agreed total of damages and is the customer's only remedy for late delivery.
- fallback: 2 per thousand per day, capped at 15%; still calculated on the late items, not on the whole PO.
- walk_away: No cap; calculated on the whole PO or on annual purchases; or the customer can claim all its losses on top of the penalty (punitive). → S1, R1
- why: A court can reduce an excessive penalty (Civil Code art. 252), but that takes a lawsuit; it is not protection you can rely on while negotiating. When the government itself is the buyer, the late-delivery penalty is capped at 20% (Key Points for Procurement Contracts (採購契約要項), point 45). A large company's terms should not be harsher than the government's.
- law: TW-309 · public model: PCC-02, PCC-01
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### CPO-REF-02 · Line-stop charges, air freight and cover-purchase price differences
- dimension: REF · LIA
- position: Not charged separately; if the customer insists, they fall under the same cap as CPO-REF-01.
- fallback: A separate cap of [FILL: 50]% of the price of the late shipment, on condition that the customer proves what it actually spent.
- walk_away: Charged by the hour of line stoppage with no cap, or including fines that the customer's own customer charges the customer. → S1
- why: Line-stop charges are calculated on the output value of the customer's production line, not on your part. One hour can exceed the gross margin on the whole order.
- law: TW-05 · TW-309
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### CPO-FM-01 · Force majeure and causes we are not responsible for
- dimension: force majeure (FM)
- position: Beyond natural disasters, war, strikes and government orders, **list expressly**: delay or defects in materials the customer specifies or supplies, changes the customer makes to specifications or drawings, and industry-wide shortages or allocation of raw materials (where we have given written notice). In these cases the delivery date is extended and no penalty applies.
- fallback: Customer-specified and customer-supplied materials, and customer changes, must stay in; raw material shortages can become "the parties will agree a new delivery date".
- walk_away: Force majeure is limited to natural disasters and war, and a delay by a supplier the customer chose still counts as our delay. → S1
- why: The customer chose the supplier, so the risk of that supplier's delay should be the customer's. This is also a classic case of a cause the debtor is "not responsible for" under Civil Code art. 230; writing it down means you don't have to argue it in court.
- law: TW-311 · public model: PCC-01 (force majeure)
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### CPO-TERM-01 · Order cancellation, quantity cuts and forecasts
- dimension: termination (TERM)
- position: If the customer cancels or cuts a confirmed PO, it pays: the full price of finished goods, the cost of work in progress plus [FILL: 10]%, and dedicated and NCNR (non-cancellable, non-returnable) materials bought for that order or for the forecast within the frozen period. Frozen period of [FILL: 3] months.
- fallback: Frozen period of 2 months; dedicated materials at actual cost, with no mark-up.
- walk_away: The customer can cancel at any time without paying anything; or we absorb all excess stock left over from the forecast. → S1
- why: You bought materials based on the customer's forecast. Without this clause, the whole cost of the customer changing its order sits in your warehouse.
- law: TW-321 (in a work contract, the party ordering the work must pay compensation if it terminates, Civil Code art. 511, by analogy)
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### CPO-LIA-01 · Liability cap
- dimension: liability & indemnification (LIA)
- position: Our total liability for each PO is capped at the amount of that PO; we are not liable for lost profits, indirect damages, or the customer's liability to third parties. Intent and gross negligence are excepted.
- fallback: Capped at the total the customer has paid in the past 12 months; personal injury and our intent or gross negligence are dealt with separately.
- walk_away: "Compensate the Buyer and its customers for all losses suffered as a result", with no cap. → R1
- why: You sell a part; the customer sells the whole machine. Without a cap, the damages are measured by the customer's product. Also, liability for intent or gross negligence cannot be excluded in advance by law (Civil Code art. 222), so the cap clause must carve out those two, or the whole clause may be held void.
- law: TW-01 · TW-05 · TW-02
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### CPO-PAY-01 · Payment terms and credit
- dimension: payment (PAY)
- position: Payment [FILL: 60] days after month-end; interest on late payment at [FILL: 5]% a year. If the customer's finances deteriorate significantly, we may require prepayment or security, failing which we may suspend shipments.
- fallback: 90 days after month-end (normal for large companies, and usually has to be accepted); we keep the right to suspend shipments.
- walk_away: More than 120 days; payment conditional on "the customer's customer paying"; or the customer can deduct any charge from the price on its own.
- why: Civil Code art. 265 (the right to withhold performance when the other side's assets have significantly decreased) lets you hold back shipments, but writing it into the contract is clearer. Also, a claim for the price of goods is time-barred after only **2 years** (Civil Code art. 127, item 8), so for customers with long-outstanding invoices, remember to send a demand or get them to acknowledge the debt.
- law: TW-25 · TW-26 · TW-324
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** The 2-year limitation period for the price of goods is a Taiwan rule (Civil Code art. 127). Look up the local limitation period for sale-of-goods claims (for example UCC § 2-725 in the US, or the Limitation Act 1980 in England) and adjust the collection reminder to match.

### CPO-PAY-02 · Deductions and set-off
- dimension: PAY · REF
- position: Any deduction by the customer (penalties, quality claims, cost sharing) requires advance written notice with a breakdown of how it was calculated; we have [FILL: 10] working days to object, and nothing may be deducted while an objection is pending.
- fallback: The customer may deduct first, but must refund within [FILL: 30] days if our objection is upheld.
- walk_away: The customer can deduct any charge from the price on its own, with no notice or breakdown.
- why: The most common cash-flow trap with large companies is "deduct first, talk later". The Fair Trade Commission's guidance for the retail and distribution sector also says charges must not be deducted from the price without a breakdown (its handling principles and explanatory guidance, see public model FTC-02). It does not apply directly to manufacturing, but it is a useful public standard in negotiation.
- law: TW-337 · public model: FTC-01, FTC-02
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### CPO-PRICE-01 · Raw material price adjustment
- dimension: price adjustment (PRICE)
- position: When the price of the main raw materials ([FILL: e.g. copper, aluminium, steel, resin]) moves by more than [FILL: 5]% according to [FILL: index or price source], the unit price is adjusted for the part above that threshold; reviewed once a quarter.
- fallback: When the price moves by more than 10%, the parties will negotiate; if they cannot agree, we may refuse new POs.
- walk_away: A fixed price for more than 12 months, with no price adjustment or renegotiation mechanism at all.
- why: The Public Construction Commission (PCC)'s model contract for procurement of goods also adjusts by a price index, adjusts only the part above 5%, and does not adjust overheads or profit (see public model PCC-01). That is a ready-made fair formula. Without an agreed mechanism, you can only ask a court to adjust the price for changed circumstances under Civil Code art. 227-2, which has a high bar and takes a long time.
- law: TW-27 · public model: PCC-01, PCC-02
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### CPO-SLA-02 · Delivery, transfer of risk and VMI warehouses
- dimension: SLA · PAY
- position: Delivery terms are [FILL: e.g. FCA our factory] (Incoterms 2020); risk passes to the customer when the goods are handed to the carrier.
- fallback: Delivered to the customer's nominated warehouse (DAP); risk passes when the customer signs for the goods.
- walk_away: Goods are held in the customer's VMI / hub warehouse, **delivery happens and the payment clock starts only when the customer draws the goods**, yet we carry the risk of loss in the warehouse, with no insurance arrangement and no maximum storage period.
- why: If nothing is agreed, risk generally passes on delivery (Civil Code arts. 373 and 374). A VMI warehouse puts months between "the goods have left the factory" and "the goods count as sold", and in the meantime loss, slow-moving stock and falling prices are all on you.
- law: TW-317
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### CPO-LAW-01 · Governing law and jurisdiction
- dimension: governing law (LAW)
- position: Laws of the Republic of China (Taiwan); the [FILL: where we are located] District Court as the court of first instance.
- fallback: The Taiwan district court where the customer is located; or arbitration in Taipei.
- walk_away: Foreign law, a foreign court or a foreign seat of arbitration, while the customer has assets in Taiwan. → R4
- why: An agreement on jurisdiction must be evidenced in writing (Code of Civil Procedure art. 24). Foreign terms make every Taiwan-law basis in this pack irrelevant.
- law: TW-338
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Replace Taiwan law and the Taiwan district court with your home law and court. Look up the local choice-of-law and forum rules; note that Taiwan is not a party to the New York Convention.

---

*Drafted by AI. Not legal advice. Positions are suggested starting points and count only once someone with authority at the company approves them.*
