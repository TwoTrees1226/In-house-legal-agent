---
translation_of: zh-TW
file: policies/delay-cascade
pack: manufacturing-tw@0.1.0
language: en
state: template
written_by: Claude (AI)
---

# The delay cascade: aligning your upstream and downstream contracts

In one sentence: **every delivery date you promise a customer must be backed by a promise from upstream; whatever upstream can't back, either don't promise it or put a cap on it.**

---

## 1. How the money leaks out

Small and mid-sized manufacturers sit in the middle. Downstream, your customers' (brands, tier-1 suppliers, large manufacturers) purchasing terms are usually written hard:

- Delivery dates are firm, and late delivery accrues liquidated damages per day
- If you cause a line stoppage, line-down charges and idle-labour charges are added on top
- The customer can switch to air freight or buy from another supplier, and you pay the difference
- The customer can cancel the order, but the materials you already stocked are yours

Upstream, your raw material suppliers and subcontract processors often have terms like:

- "Delivery dates are for reference only"
- A very broad force majeure definition, including "raw material shortage" and "allocation"
- No liquidated damages, or damages capped at the value of that batch
- No duty to warn you of a delay

When the two sides don't line up and a delay happens, one day of upstream delay can mean a day of liquidated damages plus line-down charges owed to your customer, while upstream pays nothing. This is not one badly written contract; it is **the gap between a set of contracts**. So this document doesn't look at a single contract. It looks at a chain.

## 2. What the law says by default

You need to know what happens when nothing is agreed before you know what to agree:

| Question | Default rule | Source |
|---|---|---|
| When does delay start? | If there is a fixed delivery date, you are in delay as soon as it passes; if there is no fixed date, the other side must first demand performance | Civil Code §229 (TW-311) |
| Am I liable even if it's not my fault? | If performance fails for a reason not attributable to the debtor, the debtor is not liable for delay | Civil Code §230 (TW-311) |
| Do my suppliers' and subcontractors' delays count as mine? | If the debtor's agent or person used to perform (for example, a subcontract processor) is at fault, the debtor is liable as if the fault were its own; **the parties can agree otherwise** | Civil Code §224 (TW-314) |
| What do I owe for delay? | The damage caused by the delay; while in delay, you are also liable for damage caused by force majeure | Civil Code §231 (TW-312) |
| When can the customer refuse the goods? | If performance after the delay is of no benefit to the creditor, it can refuse it and claim damages for non-performance | Civil Code §232 (TW-312) |
| Can the customer terminate straight away? | Generally it must first demand performance; but if, by the nature of the contract or by agreement, "the purpose cannot be achieved unless performed at a set time" (a time-critical obligation), it can terminate without a demand | Civil Code §254, §255 (TW-313) |
| Are liquidated damages added on top? | Unless otherwise agreed, liquidated damages are deemed a pre-estimate of the total damages; if they are excessive, the court can reduce them | Civil Code §250, §252 (TW-309) |

**Two key points:**

1. Under §224, a subcontract processor's delay is in principle yours; but whether a raw material supplier counts as your "person used to perform" is disputed in practice **[VERIFY]**. Don't bet on that dispute; settle it in the contract.
2. "Liquidated damages are deemed a pre-estimate of total damages" is only the **default**. If the customer's terms say "in addition to liquidated damages, the buyer may still claim damages", the liquidated damages become punitive, and your total exposure is the liquidated damages plus all damages. That sentence needs to be changed.

> **Jurisdiction swap:** Outside Taiwan, check how your governing law treats liquidated damages and penalty clauses before relying on the default above.

## 3. Six tools for alignment

### Tool 1 · Confirm upstream first, then reply with a delivery date

Before sales replies to a customer with a delivery date, production control must have three numbers:

| Number | How to get it |
|---|---|
| A. The **written, confirmed** lead time for critical parts | The supplier's order acknowledgement, not what their salesperson said, and not the standard lead time in a catalogue |
| B. Our own production and inspection time | Production schedule |
| C. Buffer | `lead_time_buffer_days` in `reserved.toml`; we suggest 5 business days |

**The delivery date you give the customer ≥ A + B + C.** Anything shorter triggers S1 and needs the General Manager's decision. This rule needs no lawyer, only production control and sales both following it.

### Tool 2 · Write "what I can't control" into the exclusions

The customer contract's force majeure or exclusion clause should cover:

- Delays by suppliers or parts the customer **designated** (designated materials)
- Late or defective parts the customer **supplied** (customer-supplied materials)
- Delays caused by the customer changing drawings, specifications or quantities (the delivery date is extended automatically, by at least the number of days the change caused)
- Industry-wide raw material shortages or allocation, provided we gave written notice within [FILL: 5] business days

The logic for designated and customer-supplied materials is simple: the customer chose the supplier, so the customer should carry the delay risk. Under Civil Code §230, causes like these may already be "not attributable" to you; writing them into the contract means you don't have to argue the point in court.

### Tool 3 · Align liquidated damages

| Downstream (customers) | Upstream (suppliers, subcontractors) |
|---|---|
| No more than [FILL: 1‰] per day, in total no more than [FILL: 10]% of the value of the **delayed items** | If you can negotiate it, ask for matching liquidated damages; at minimum, a right to claim from them when their delay gets us penalised |
| Calculated on the delayed items or batch, not the whole order | Subcontract processing: liquidated damages matching downstream, or capped at [FILL: 20]% of the processing fee |
| Liquidated damages are the **sole** remedy, deemed a pre-estimate of total damages | Keep the right to claim damages beyond liquidated damages |
| Line-down charges, air freight and price differences are **not charged separately**, or are all folded into the same cap | Write in as much of the actual line-down and air freight cost as you can pass on |

**Reference benchmark:** point 45 of the Public Construction Commission, Executive Yuan (PCC) "Key Points for Procurement Contracts" (採購契約要項) caps late-delivery liquidated damages at 20% of the total contract price; the "Model Contract for Procurement of Property" (財物採購契約範本) (latest version 1141230, i.e. 2025-12-30) defaults to 1‰ per day when the agency leaves the rate blank. This is the cap the government sets for itself when it is the buyer. When a large customer wants you to accept terms stricter than the government's, it is a public standard you can cite in negotiation (see `jurisdictions/public-models.md`).

### Tool 4 · The early-warning notice chain

- Upstream contracts: when the supplier knows a delay is likely, it gives written notice within [FILL: 2] business days, stating the cause, the new delivery date and alternatives.
- Downstream contracts: when we know a delay is likely, we give the customer written notice within [FILL: 5] business days.
- **The upstream notice period must be shorter than the downstream notice period.** The days in between are your time to decide whether to switch suppliers, run overtime or deliver in batches.
- After receiving notice, the customer must reasonably cooperate to reduce losses (for example, by accepting partial deliveries).

### Tool 5 · Forecasts and dead stock

The customer's forecast is not an order, but to meet delivery dates you stock long-lead parts based on it. Once the customer cancels, those materials become dead stock.

- Customer contracts: the customer is responsible for dedicated materials, long-lead materials and non-cancellable, non-returnable (NCNR) parts needed for forecast quantities **within the frozen period** (for example, the next [FILL: 3] months).
- Upstream contracts: for long-lead parts, try to get the flexibility to cancel or postpone, or at least know which parts are NCNR and mark them on the materials list.
- Align the periods on both sides: the period the customer is responsible for ≥ the parts' lead time.

### Tool 6 · Lay the groundwork for claims in advance

When a delay happens and you want to claim against upstream, you need evidence. So for every delay, keep:

- The delivery date upstream originally confirmed in writing (A in Tool 1)
- Upstream's delay notice, or the fact that there was none
- The customer's penalty notice and deduction details
- Your mitigation measures and their cost

Civil Code §225 II provides that where the debtor, because of the event that made performance impossible, has a claim for damages against a third party, the creditor may ask for that claim to be assigned to it (TW-315). In practice it is more common to agree: "Where an upstream delay causes the customer to deduct money from us, upstream shall compensate us for the amount deducted, up to [FILL]."

## 4. The gap table: once a quarter

Take the contracts with your main customers and main suppliers and fill in this table. Every cell is a number, not a paragraph:

| Item | Main customer A to us | Us to key supplier X | Gap | Who carries the gap |
|---|---|---|---|---|
| Delivery date certainty | Firm | For reference | | |
| Late-delivery liquidated damages (per day / cap) | | | | |
| Line-down charges, air freight | | | | |
| Does force majeure include raw material shortage? | | | | |
| Delay notice period | | | | |
| Liability for materials when an order is cancelled | | | | |
| Quality claim period | | | | |
| Payment terms | | | | |

**A gap doesn't always have to be closed, but someone must decide to carry it.** Where the gap is too large and can't be negotiated, the fix is usually operational rather than legal: dual sourcing, safety stock, a higher price.

## 5. When a delay actually happens

1. **Give written notice immediately** downstream (within the Tool 4 deadline), stating the cause, the new delivery date and the mitigation plan.
2. If the cause is designated materials, customer-supplied materials, a specification change or force majeure, **expressly cite the contract clause in the notice**.
3. At the same time, give upstream written notice to preserve your claim.
4. When the customer sends a penalty notice or deducts money, **don't agree verbally**; first check the contract's cap and calculation method.
5. If the amount exceeds [FILL] or the customer says it is terminating, pass it to the Legal Point Person to handle under the authority matrix; if E1 applies, bring in outside counsel.

---

*Drafted by AI. Not legal advice. The liquidated damages and delivery figures are suggested starting points and only count once someone in the company with authority approves them.*
