---
translation_of: zh-TW
file: playbook/oem-odm-sell
contract_type: OEM / ODM contract manufacturing agreements (including development and moulds/tooling)
posture: sell
decision_type: sell.oem_odm
pack: manufacturing-tw@0.1.0
language: en
written_by: Claude (AI)
---

# Playbook: OEM / ODM contract manufacturing (seller)

**When to use:** A brand customer hires you to make products that carry its brand. In OEM, the customer provides the design and you build to it; in ODM, you design it and the customer puts its brand on it.

**First, be clear whether it is OEM or ODM.** The risks run in opposite directions:

| | OEM (customer designs) | ODM (we design) |
|---|---|---|
| Who is responsible for design defects | Customer | Us |
| Who owns the design results | Customer | Should be us, with the customer getting a right to use |
| Biggest risk | Being asked to vouch for the customer's design | Giving away our own design and process to the customer |

Many contracts mix the two, and end up with ODM liabilities paired with OEM rights. Every row in this playbook treats them separately.

**Every row is `state: template`.**

---

### OEM-IP-01 · Development results and process know-how
- dimension: IP ownership (IP)
- position: Designs, drawings and trademarks the customer provides belong to the customer; our processes, jig and fixture (治具) designs, inspection methods, production know-how and any **general-purpose** improvements made during development belong to us. In ODM, the product design belongs to us, and the customer gets a non-exclusive right to use it on that product for the term of the contract.
- fallback: In ODM, the appearance and exclusive-feature designs **developed specifically for the customer** belong to the customer, but we keep the general technology and processes; ownership transfers only after the customer has paid the development fee in full.
- walk_away: "All intellectual property rights and improvements arising in the course of development belong to Party A", covering our processes too. → R2
- why: If nothing is agreed, for commissioned development the right to apply for a patent belongs to the inventor's side, and the party who paid may only use the invention (Patent Act art. 7(3)); for copyright works, the commissioned party is the author and owns the economic rights, and the party who paid may use the work (Copyright Act art. 12). **The default favours you, so the customer will always want to change it.** Once the change reaches your processes, you are giving away the skills you make your living from.
- law: TW-08 · TW-329
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OEM-IP-02 · Production transfer and handing over documents
- dimension: IP · TERM
- position: When the contract ends, we return the drawings the customer provided and the moulds/tooling the customer owns; we are not responsible for moving production to another factory and do not hand over work instructions or process parameters.
- fallback: Paid help with the transfer, fee to be agreed; we hand over only documents at the level of the customer's product specification, not our process.
- walk_away: Hand over, free of charge, complete process documents and the list of raw material sources, and help the customer start mass production at another factory. → R2
- why: This clause lets the customer take your production capability away at any time and switch to a cheaper factory.
- law: TW-28
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OEM-IP-03 · Ownership and retention of moulds/tooling
- dimension: IP · PAY
- position: Once the customer has **paid the tooling fee in full**, ownership of the moulds/tooling passes to the customer, and we store them free of charge until [FILL: 6] months after the contract ends; normal wear during storage and the cost of replacing tooling at the end of its life are for the customer. If the customer has unpaid amounts, we may retain the tooling.
- fallback: Where the tooling fee is spread over the unit price, it counts as paid in full once cumulative shipments reach [FILL: quantity]; until then, ownership stays with us.
- walk_away: The tooling belongs to the customer though the fee is unpaid, we still carry storage and repair duties, we may not retain it, and the customer can take it back at any time.
- why: Tooling is often the most expensive asset in an order. Civil Code art. 928 gives a creditor who holds another person's movable property, where the debt is connected to that property, a right of retention (留置權) if the debt is due and unpaid. Customer contracts often say "Party B waives its right of retention"; delete that sentence or attach conditions to it.
- law: TW-325
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OEM-LIA-01 · Product liability and insurance
- dimension: liability & indemnification (LIA) · compliance (COMP)
- position: Liability arising from design defects, labelling and warnings, and marketing claims is the customer's (all design in OEM, and the parts the customer specified in ODM); manufacturing defects are ours, within the cap in CPO-LIA-01. Each side buys product liability insurance with cover of [FILL: NT$ ____], and the customer names us as an additional insured.
- fallback: No cap on liability for personal injury caused by a manufacturing defect, but other damage stays capped; we buy insurance and name the customer as an additional insured.
- walk_away: All product liability and recall costs are ours, whether design or manufacturing, with no cap. → R1, S2
- why: Consumer Protection Act art. 7 makes businesses that design, produce or manufacture goods liable, generally without any need to prove fault, and jointly; consumers can claim against you regardless (TW-330). The contract can only decide **how the two sides share it between themselves**, so the sharing should follow "who caused it".
- law: TW-330 · TW-01
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OEM-ETH-01 · Exclusivity and non-compete
- dimension: morality and restrictions (ETH) · termination (TERM)
- position: We do not accept exclusivity or a non-compete. We will not make products for others using the customer's trademarks or the customer's exclusive designs.
- fallback: Limited to products of the customer's **exclusive design**, for no longer than the contract term plus 6 months, and effective only if the customer buys at least [FILL: amount] a year.
- walk_away: We may not make "the same or similar products" for any third party, with no limit in time or territory and no matching purchase commitment. → R3
- why: A small or mid-sized factory survives by selling its capacity to many customers. Tying up the production line with a vague "similar products" clause puts the fate of the whole factory in one customer's hands.
- law: TW-337
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OEM-PRICE-01 · Annual price-down
- dimension: price adjustment (PRICE)
- position: No fixed annual price-down (年降); unit prices are reviewed each year based on actual costs and volumes.
- fallback: Annual price-down capped at [FILL: 2]% for at most [FILL: 3] years, on condition that the customer's annual purchases reach [FILL: quantity]; the raw material price adjustment clause (CPO-PRICE-01) applies first.
- walk_away: A price cut of 5% or more every year, with no time limit, and no price increase allowed when raw material prices rise. → R3
- why: Annual price-downs are common in the automotive and electronics industries. An unconditional annual price-down, combined with rising raw material prices, means that three years on you are making this product at a loss.
- law: TW-27
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OEM-PUB-01 · Trademark and brand use
- dimension: publicity (PUB)
- position: We use the customer's trademarks on products and packaging only as the customer instructs; the customer warrants that its trademarks and designs do not infringe third-party rights, and handles any infringement claims.
- fallback: Each side warrants the parts it provides.
- walk_away: We must warrant that the customer's trademarks and designs do not infringe.
- why: Whoever's brand is on the product has to make sure the brand is clean.
- law: —
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OEM-SLA-01 · Development milestones and fees
- dimension: SLA · PAY
- position: Development proceeds in stages (design, sampling, pilot run, mass production), and each stage moves to the next only after the customer confirms in writing; the development fee is paid by stage, and "successful mass production" is not the only condition for payment.
- fallback: [FILL: 50]% of the development fee paid on signing and the rest when the pilot run is confirmed; amounts already paid are not refunded if mass production does not happen.
- walk_away: The whole development fee depends on mass production or the customer's final acceptance, and the customer can refuse acceptance without giving reasons.
- why: Development is work under a work contract (承攬) (Civil Code art. 490), and payment is generally due when the work is completed (Civil Code art. 505). Without stages, the customer can withhold payment indefinitely just by "not accepting".
- law: TW-320 · TW-321
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OEM-COMP-01 · Export control and end use
- dimension: compliance (COMP)
- position: The customer is responsible for confirming that the product's end use and destination comply with export controls; we may ask the customer for an end-use statement and, if we have concerns, suspend shipments without liability for delay.
- fallback: Each side is responsible for its own exports.
- walk_away: We must warrant that the entire supply chain and end use comply with every country's controls, and we have no right to suspend. → R4, E7
- why: Strategic high-tech goods may not be exported without a permit, and their use and end user must be declared truthfully (Foreign Trade Act art. 13); the consequences of a breach cannot be fixed by contract.
- law: TW-335
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

---

*Drafted by AI. Not legal advice. Positions are suggested starting points and count only once someone with authority at the company approves them.*
