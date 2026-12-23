---
translation_of: zh-TW
file: authority/reserved
pack: manufacturing-tw@0.1.0
language: en
calibrated_for: manufacturing-tw
state: template
rule: If any item is triggered, ignore the amount and use the reserved matters row in the authority matrix (General Manager decides, Legal Point Person consents)
written_by: Claude (AI)
---

# Reserved Matters

> This file explains. The switches and numbers that take effect are in `reserved.toml`; where the two differ, `reserved.toml` wins.

**No matter how small the amount, if any of the items below applies, escalate it.** A NT$50,000 trial production order whose back-of-form terms say "if a delay causes Party A's line to stop, Party B shall bear all losses for the stoppage period" may be the most dangerous document of the quarter.

## Calibration rules

The `setup` principle: **calibrate, don't rewrite.** Do only three things: delete what truly doesn't apply, set the numbers in square brackets, and keep this pack's two manufacturing-specific items (S1, S2). **Do not add any more.** Adding up to ten items will not make you safer. It will only turn every contract RED, and within a quarter everyone will be working around this document.

---

## R1 · Liability that goes beyond the company itself

- Uncapped liability for damages or indemnity; or a cap hollowed out by carve-outs (see the boundedness test in `review`)
- "Party B shall compensate Party A and Party A's customers for all damage suffered as a result", especially where this includes claims from the customer's customers and end consumers
- The company guaranteeing someone else's debt, providing security or endorsements, or issuing a performance bond or bank guarantee above [FILL: NT$ ____]
  - Company Act art. 16(1): unless other laws or the articles of incorporation allow it to give guarantees, a company **may not act as a guarantor at all**; if it does, the responsible person is personally liable on the guarantee (TW-09). [FILL: whether the articles of incorporation allow guarantees]
- All liquidated damages (delivery, quality, other) together could exceed [FILL: suggested 10]% of the value of that order or of that year's orders
- Lending company funds to others in any form (Company Act art. 15)

> **Jurisdiction swap:** Company Act art. 16 has no general equivalent in the US or UK; check the company's articles, board authority and corporate benefit instead.

**Why R1 matters especially in manufacturing:** you sell one component; your customer sells a whole car or a whole server. When the component fails, the damage is measured by "the customer's product", not by "your component". A ten-dollar screw can make you pay for a whole production line.

## R2 · Transferring or encumbering intellectual property and technology

- Giving the customer rights in **know-how** such as process parameters, formulas, jig and fixture designs or inspection methods, or agreeing that "all improvements arising during development belong to Party A"
- The customer asks for complete process documents, standard operating procedures (SOPs) or a list of raw material sources, or asks us to help move production to another factory
- An exclusive licence, or being barred from using our own technology after the contract ends
- Tooling partly paid for by the customer, where the contract says "ownership of the tooling belongs to Party A and Party B may not retain it for any reason", with no condition that it be paid in full
- Our drawings or samples handed to a subcontractor or customer without a ban on reverse engineering

## R3 · Taking away the company's exits

- Exclusive supply or a non-compete (not making similar products for other customers) for longer than [FILL: suggested 12] months, or with no defined scope
- A minimum purchase commitment by us (as buyer) above [FILL: NT$ ____] or for [FILL: 12] months or more
- We (as seller) commit to **guaranteed supply volumes or reserved capacity**, but the customer makes no matching purchase commitment
- Annual price down of more than [FILL: suggested 3]% a year, or annual price down with no end date
- Most-favoured-customer (MFN) clauses: if we give another customer a lower price, this customer automatically gets it too
- Auto-renewal for longer than [FILL: suggested 1] year with no opportunity to give notice of non-renewal
- Incorporating a document **that the other side can change on its own, without notice, and without giving us a right to exit**, for example "as set out in Party A's latest supplier manual"

## R4 · Governing law or place of disputes outside Taiwan

- The governing law is not the law of the Republic of China (Taiwan)
- The seat of arbitration or the court with jurisdiction is outside Taiwan; or is in a place where the other side **has no assets at all**
- Involves countries, entities or persons on export control or economic sanctions lists; or the customer asks us to sign an end-use statement
- **Calibration on the buying side:** when buying from a major international vendor on its non-negotiable online or standard terms (for example, industrial software licences, or online orders from component distributors), with a first-term commitment ≤ [FILL: the buy-side X], foreign governing law **does not trigger R4**. Instead, the Legal Point Person keeps one X1 acceptance record, which carries over to later orders from the same vendor.

## R5 · The other side is a regulator or in a regulated industry

- Customers subject to the Government Procurement Act, such as government agencies, state-owned enterprises and schools
- Defence and military-related work (including indirect supply)
- Products with **statutory quality system or registration requirements**, such as medical devices, automotive parts and food-contact materials
- Contracts that need prior filing, a licence or a regulator's consent before they can be performed

## R6 · No benchmark to compare against

- An important dimension of the contract has **no `approved` row** in the playbook. `template` and `proposed` do not count.
- This will trigger often in the early days of adoption. That means the system is working, not failing. Each decision written back into the playbook means it triggers once less.

---

## S1 (manufacturing-specific) · The cascade risk of delivery dates and line stoppages

- Delivery liquidated damages of more than [FILL: suggested 1]‰ (per mille) a day, or a total above [FILL: suggested 10]% of the order value; or liquidated damages with no cap
- On top of agreed liquidated damages, the customer can also claim full damages (punitive liquidated damages, Civil Code art. 250, TW-309)
- **Line-stop charges, idle labour charges, emergency air freight costs, and the price difference for buying from another factory** are borne by us, with no cap
- The delivery date we reply with is **shorter than**: the delivery date our upstream supplier confirmed in writing + our production time + a buffer of [FILL: suggested 5] working days
- The customer's forecast drives our material purchasing, but if the customer cancels or cuts volume, we absorb all long-lead-time parts and dead stock; we suggest the customer be responsible for dedicated materials within at least [FILL: suggested 3] months of forecast
- Delays in materials the customer specified or supplied still count as our delay

**Why this is reserved:** this is where small and medium-sized manufacturers lose money most often, and the money is not lost in one go; it drains away slowly, order by order. Downstream liquidated damages are certain, while upstream suppliers' delivery dates are often "for reference only". If the terms on the two sides are not aligned, the loss in the middle falls entirely on you. For the detailed approach, see `policies/delay-cascade.md`.

## S2 (manufacturing-specific) · Duties the law places directly on the factory

These duties come from the law itself. Whatever the contract says, you cannot push them away; you can only manage them well:

- **Compliance declarations:** signing declarations or warranties on RoHS, REACH, conflict minerals, carbon footprint and the like, when we have no matching upstream documents to back them up
- **Certifications:** declaring or warranting that we hold certifications we **have not yet obtained** (for example, IATF 16949, ISO 13485)
- **Contracted work on our premises:** letting outside contractors do high-risk work on our site (hot work, work at height, confined spaces, electrical work, lifting). Under the Occupational Safety and Health Act, the principal business must assess the risks and inform the contractor in advance, and must set up a joint coordination organisation when working together; if a breach leads to injury to the contractor's workers, we may be jointly liable with the contractor (TW-331, TW-332)
- **Entrusted waste disposal:** entrusting the removal and treatment of industrial waste. If the contractor does not dispose of it properly and we did not take reasonable care, we may be jointly liable with the contractor for the clean-up and for restoring the environment (TW-334)
- **Product liability for consumer goods:** our products reach the consumer market directly or through a brand owner, and we are the designer, producer or manufacturer. Liability under Consumer Protection Act art. 7 is in principle liability without fault, and cannot be excluded against consumers by contract (TW-330)

> **Jurisdiction swap:** these duties come from Taiwan's Occupational Safety and Health Act, Waste Disposal Act and Consumer Protection Act; replace them with your own country's rules on contractor safety on site, waste producer duties and strict product liability.

**Why this is reserved:** when one of these goes wrong, there can be civil damages, administrative fines and even criminal liability all at once, and the party liable is "the factory" itself. A contract can only share the liability, not remove it.

---

## Record of deletions and changes

| Date | Who | What was done | Why |
|---|---|---|---|
| [FILL] | [FILL] | Example: deleted R5 medical devices | We do not make medical devices |

---

*Drafted by AI. Not legal advice.*
