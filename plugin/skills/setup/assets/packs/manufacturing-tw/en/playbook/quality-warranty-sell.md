---
translation_of: zh-TW
file: playbook/quality-warranty-sell
contract_type: Quality agreements, warranty, recalls and epidemic failures
posture: sell
decision_type: sell.quality_agreement
pack: manufacturing-tw@0.1.0
language: en
written_by: Claude (AI)
---

# Playbook: quality agreements and warranty (seller)

**When to use:** The customer asks you to sign a "quality assurance agreement", "supplier quality manual" or "warranty agreement", or a framework agreement has chapters on quality and recalls. Large companies usually send these out from their quality department; purchasing barely looks at them and sales even less, but **the biggest claims are all in here**.

**First:** This document is often signed between quality staff on each side, yet it commits the company to very large compensation. Under this pack's authority matrix it goes through `sell.quality_agreement`, and large amounts need the general manager.

**Every row is `state: template`.**

---

### QA-SLA-01 · Incoming inspection and deemed acceptance
- dimension: service delivery (SLA, quality)
- position: The customer must complete incoming inspection within [FILL: 10] working days of receiving the goods and give written notice of any defect straight away; if it does not give notice in time, the goods count as accepted, except for defects that an ordinary inspection could not have found.
- fallback: Inspection period extended to 20 working days; sampling by an AQL both sides agree.
- walk_away: The customer has no duty to inspect, can return goods and claim whenever it finds a defect, and the contract expressly excludes Civil Code art. 356.
- why: Civil Code art. 356 requires the buyer to inspect promptly and to give notice straight away when it finds a defect; a buyer who fails to give notice is treated as having accepted the goods, except for defects an ordinary inspection could not have found. **This is the seller's most important protection under the law**, and large-company contracts often remove it with a single sentence.
- law: TW-318
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** The buyer's duty to inspect and give prompt notice is Taiwan's Civil Code art. 356. Look up the local equivalent (for example UCC § 2-607(3) in the US, or CISG arts. 38 and 39 for international sales) and check whether it can be excluded by contract.

### QA-LIA-01 · Warranty period and scope
- dimension: liability & indemnification (LIA)
- position: Warranty of [FILL: 12] months from delivery; the warranty remedy is repair, replacement or refund, at our choice; this is the customer's **only** remedy for quality defects.
- fallback: Warranty of 24 months, or [FILL: 12] months from when the customer ships its product, but no more than [FILL: 30] months from our delivery.
- walk_away: A warranty period matching the customer's warranty to its end customers, with no cap; or the customer can claim all losses on top of the warranty.
- why: If nothing is agreed, warranty claims for defects lapse if not exercised within 6 months after notice, or 5 years after delivery (Civil Code art. 365). A clear warranty period and remedy tell you how long you are exposed. If the seller deliberately hid a defect, a clause that excludes or limits the warranty is void (Civil Code art. 366), so don't write "no liability in any case".
- law: TW-319
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### QA-REF-01 · Epidemic failure
- dimension: refunds, clawbacks, penalties (REF)
- position: "Epidemic failure" means a defect rate above [FILL: 2]% within [FILL: 12] months of delivery, from the same root cause and in the same lot, confirmed by joint analysis. When it occurs, we pay the cost of repairing or replacing that lot plus reasonable rework labour, capped in total at [FILL: 100]% of the price of that lot.
- fallback: Capped at 200% of the price of that lot; the cost of removing and refitting parts on the customer's production line is included but stays within the cap.
- walk_away: No definition, the customer decides alone, and the costs include the customer's recalls, end-customer claims and loss of goodwill, with no cap. → R1, S1
- why: The epidemic failure clause carries the largest exposure in a quality agreement. Without a definition and a cap, a single root cause can cost you several years of profit.
- law: TW-05 · TW-309
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### QA-LIA-02 · Sharing recall costs
- dimension: LIA · compliance (COMP)
- position: Recall costs are shared in proportion to the causes each side contributed; our share is capped at [FILL: the price paid for that product in the past 12 months]. Before deciding on a recall, the customer must notify us and provide its analysis.
- fallback: Capped at the price paid in the past 24 months; for a recall the customer decides on without notifying us, we pay only the part confirmed to be our fault.
- walk_away: Whatever the cause, we pay all recall costs, with no cap. → R1, S2, E5
- why: Where there are facts showing a product may endanger consumers' safety and health, the business must recall it immediately (Consumer Protection Act art. 10); that is a legal duty to the outside world. Between the two sides, costs should be split by who caused the problem.
- law: TW-330
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### QA-REF-02 · PPM targets and quality deductions
- dimension: REF
- position: The defect-rate target (PPM) is an improvement indicator; missing it triggers the 8D corrective action process, not a direct deduction.
- fallback: After [FILL: 3] consecutive months of missing the target, a deduction capped at [FILL: 1]% of that month's invoices, with a calculation breakdown provided before deducting.
- walk_away: A per-piece penalty for every PPM above target, with no cap, deducted straight from the price.
- why: A quality target is a management tool. It should not become a second set of penalties.
- law: TW-309
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### QA-CHG-01 · Change notification (PCN)
- dimension: change control (CHG)
- position: When we change raw materials, processes or production site, we notify the customer in writing [FILL: 30] days in advance; if the customer does not object within [FILL: 15] days, it counts as consent.
- fallback: Major changes (affecting form, fit, function or reliability) need the customer's written approval; for other changes, notice is enough.
- walk_away: Every change (including sub-tier suppliers) needs the customer's written approval, with no deadline for the customer, who may simply not reply.
- why: It is reasonable for the customer to want to know about changes; but an approval right with no deadline lets the customer decide when you may switch suppliers or cut costs.
- law: —
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### QA-AUD-01 · Customer audits
- dimension: audit (AUD)
- position: At most one on-site audit a year, with [FILL: 15] working days' notice, limited to the production lines and quality records for the customer's products, with no access to other customers' data or processes.
- fallback: One extra audit after a major quality incident, with 5 working days' notice.
- walk_away: Unannounced audits, bringing third parties (including the customer's other suppliers) into the plant, and taking photos or copying process documents. → R2
- why: An audit is a tool to reassure the customer, but it can also be a way for technology to leak out.
- law: TW-28
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### QA-COMP-01 · Compliance declarations (RoHS, REACH, conflict minerals, carbon emissions)
- dimension: compliance (COMP)
- position: We issue declarations based on documents from our upstream suppliers, limited to "to the best of our knowledge, based on information provided by our suppliers"; if upstream information is false, we help the customer claim against the upstream supplier.
- fallback: We warrant the materials we chose ourselves; for customer-specified materials, we rely on the specified supplier's documents.
- walk_away: An unconditional warranty that the whole supply chain complies with every country's laws, with full liability for fines and recalls. → S2
- why: All you can control is the documents you receive. Warranting what you cannot see means taking on a risk you have no way to manage. Before signing, check that you actually have the matching upstream documents in hand.
- law: —
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

---

*Drafted by AI. Not legal advice. Positions are suggested starting points and count only once someone with authority at the company approves them.*
