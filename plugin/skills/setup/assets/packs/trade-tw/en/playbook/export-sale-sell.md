---
translation_of: zh-TW
file: playbook/export-sale-sell
contract_type: Export and domestic sales (quotations, proforma invoices, sales confirmations, General Terms of Sale, buyer purchase orders)
posture: sell
decision_type: sell.export.our_terms / sell.export.negotiated / sell.domestic
pack: trade-tw@0.1.0
language: en
---

# Playbook: export and domestic sales (seller)

**The most common mistake is not a badly worded clause. It is having no terms at all.** For most traders, the "contract" is a proforma invoice (PI) plus a few emails. So the first job of this playbook is to make your General Terms of Sale **actually become part of the contract**.

**When reviewing, look at `mirror` first on every row: has the supplier promised us what we are promising the buyer?**

**Every row is `state: template`.**

---

### EXP-FORM-01 · How the contract is formed, and whose terms count
- dimension: LAW
- position: Print on every quotation, PI and sales confirmation: "This transaction is governed by the Seller's General Terms of Sale (attached, or at a web address); placing an order means the Buyer accepts them; other terms on the Buyer's purchase order do not apply unless the Seller agrees in writing." For a new customer's first transaction, get the General Terms of Sale signed and returned.
- fallback: If the buyer insists on its PO terms, send it to `sell.export.negotiated` for a clause-by-clause comparison, and list on the PI the "following terms do not apply".
- walk_away: Shipping when the buyer's PO terms conflict with our terms and neither side has dealt with it in writing.
- mirror: IMP-FORM-01
- why: An acceptance that adds to, limits or changes the offer is treated as a rejection of the original offer and a new offer (Civil Code (民法) §160 II; CISG §19 takes a similar approach). With POs and PIs going back and forth, at the moment of shipment it may be the other side's terms that form the contract.
- law: TW-23 · TW-100 · TW-116
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-INCO-01 · Trade terms (Incoterms®)
- dimension: SLA
- position: FCA (containers) or FOB (bulk), stating Incoterms® 2020 and the specific place, e.g. "FCA Taichung Port, Incoterms® 2020".
- fallback: CIF/CIP to the port of destination; we are responsible for insurance, insured at 110% of the invoice value.
- walk_away: DDP to a country where we have no importer status and are unfamiliar with the duties and regulations; or DDP to a sanctioned or controlled region (S1).
- mirror: IMP-INCO-01
- why: Incoterms decide when risk passes, who pays freight and insurance, and who handles customs clearance. DDP means we have to act as the importer in the importing country and pay local duties; when duties change, the profit is gone. Note: Incoterms do not deal with when ownership passes, and do not deal with payment.
- law: TW-118 · TW-103
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-TITLE-01 · Retention of title
- dimension: PAY
- position: Ownership stays with the seller until the price has been paid in full.
- fallback: Insist only for open-account sales; can be dropped for L/C or prepaid sales.
- walk_away: —
- mirror: —
- why: If the buyer goes bankrupt, retention of title may let us recover the goods. But whether it works depends on the law where the goods are located, and many countries require registration, so don't treat it as the only protection.
- law: TW-103
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-PAY-01 · Payment terms
- dimension: PAY
- position: Follow the payment ladder in `payment-lc.md`: new customers prepay or use a sight L/C; existing customers within their approved credit limit.
- fallback: See PAY-TERM-01 in `payment-lc.md`.
- walk_away: Shipping beyond the credit limit, or handing over the original bill of lading before payment is received (S2).
- mirror: PAY-TERM-01
- why: A trading company's biggest losses usually come from not getting paid, not from the clauses.
- law: TW-25
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-INSP-01 · Buyer's inspection and notice period
- dimension: SLA
- position: The buyer shall inspect the goods within [FILL: 14] days after they arrive at the destination, and give written notice of any quantity or visible defects within [FILL: 7] days, with a survey report or photos; hidden defects must be notified within [FILL: 7] days after discovery, and in any case no later than [FILL: 12] months after delivery. Late notice is treated as acceptance.
- fallback: Extend the notice period to 30 days, with the outer limit matching the warranty period in EXP-WAR-01.
- walk_away: No notice period at all, or a notice period longer than the mirror (what the supplier gives us) with no one bearing the gap.
- mirror: IMP-INSP-01
- why: Under the CISG, the buyer only needs to give notice within a "reasonable time", which can run up to two years after the goods are actually handed over (CISG §39). Under the Taiwan Civil Code, the buyer must inspect promptly and notify immediately (Civil Code §356). This row decides how long we are responsible to the buyer, while the supplier is responsible to us only until the date set in IMP-INSP-01.
- law: TW-101 · TW-102 · TW-117
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-WAR-01 · Quality warranty and remedies
- dimension: SLA
- position: We warrant that the goods conform to the specifications and samples confirmed in writing by both sides, for [FILL: 12] months after shipment. No warranty of fitness for a particular purpose unless agreed in writing. Remedies are limited to repair, replacement or refund of the price of that batch, at the seller's choice.
- fallback: Extend the warranty period, but to no more than the mirror's warranty period plus [FILL: 3] months; for the extra time, replacement only.
- walk_away: A warranty period 6 months or more longer than the mirror, or a warranty of "fitness for the buyer's purpose" when we don't know the purpose.
- mirror: IMP-WAR-01
- why: "Fitness for a particular purpose" is the hardest promise for a trader to control, because we are not the manufacturer and usually don't know what the buyer will use the goods for.
- law: TW-101 · TW-05
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-LIA-01 · Liability cap and consequential loss
- dimension: LIA
- position: The seller's total liability per order is capped at the value of that order; the seller is not liable for lost profits, downtime losses, liquidated damages owed to third parties, or loss of goodwill. This does not apply to intentional misconduct or gross negligence.
- fallback: Raise the cap to [FILL: 150]% of the order value; or cap it at the amount insured under our product liability insurance.
- walk_away: No cap, or no exclusion of consequential loss. → R1
- mirror: IMP-LIA-01
- why: By default, Civil Code §216 includes lost profits in damages. One day of the buyer's production line standing still can cost several times the whole order. The cap must expressly exclude intentional misconduct and gross negligence; otherwise that part is void under Civil Code §222, which then casts doubt on whether the whole clause is valid.
- law: TW-05 · TW-01
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-LD-01 · Liquidated damages for late delivery
- dimension: REF
- position: No liquidated damages; if delivery is more than [FILL: 30] days late, the buyer may terminate the undelivered part of that order and recover any amount already paid.
- fallback: 0.5% per week of delay, capped at 5% of the order value, as the sole remedy for delay.
- walk_away: A cap above 10%, or the right to claim other damages on top of the liquidated damages. → R1
- mirror: IMP-LD-01
- why: Our delivery dates depend on the factory and the shipping schedule. Before promising the buyer liquidated damages, first make sure the factory has made the same promise to us. A court can reduce excessive liquidated damages (Civil Code §252), but don't count on a reduction.
- law: TW-04
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-FM-01 · Force majeure and suspension of performance
- dimension: FM
- position: Force majeure includes natural disasters, war, epidemics, port closures, strikes, **government bans, refusal or revocation of an export licence, sanctions**, and a supplier's inability to deliver for any of these reasons. When it occurs, the seller may suspend performance; if it lasts more than [FILL: 60] days, either side may terminate the unperformed part.
- fallback: Delete "supplier's inability to deliver", but keep the other items.
- walk_away: Force majeure does not cover government bans and export licences, or we remain liable for delay when it occurs.
- mirror: IMP-FM-01
- why: When an export licence is refused or new sanctions are imposed, we legally **cannot** ship. Without this clause, not shipping is a breach.
- law: TW-110 · TW-111
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-PRICE-01 · Price, duties and exchange rates
- dimension: PRICE
- position: Prices exclude the importing country's customs duties, anti-dumping duties, VAT and other taxes and charges, which the buyer bears. Quotations are valid for [FILL: 30] days.
- fallback: If, between order acceptance and shipment, our purchase cost changes by more than [FILL: 5]% because of duties or exchange rates, the two sides renegotiate the price; if they can't agree, either side may cancel the unshipped part.
- walk_away: A long-term fixed-price contract (over 6 months) in which we bear the duties at the destination.
- mirror: IMP-PRICE-01
- why: Since 2025, tariffs in many countries have changed often. A DDP or duty-inclusive quotation means we carry the policy risk for the buyer.
- law: —
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-COMP-01 · Export controls, sanctions and end use
- dimension: COMP
- position: The buyer represents that the goods will not be used for weapons of mass destruction or military purposes, and will not be resold or transshipped to controlled or sanctioned countries, organisations or individuals; agrees to provide an End-Use Certificate when the seller asks; and if it breaches this, the seller may terminate the contract immediately without liability.
- fallback: Keep only "comply with applicable export control laws" plus "the seller is not liable when the law prevents it from performing".
- walk_away: The buyer refuses to explain the end use, or refuses to provide an End-Use Certificate. → S1, E3
- mirror: —
- why: According to guidance from the International Trade Administration, Ministry of Economic Affairs (formerly Bureau of Foreign Trade), unwillingness to explain the end use is one of the most typical red flags. A clause cannot protect us from criminal liability, but it lets us lawfully stop shipping when we find a problem. For the screening steps, see `policies/screening-checklist.md`.
- law: TW-110 · TW-111 · TW-112
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-LAW-01 · Governing law and the CISG
- dimension: LAW
- position: The law of the Republic of China (Taiwan) applies, and the CISG is expressly excluded.
- fallback: Accept the law of the buyer's country. In that case the CISG is likely to apply automatically, so **use the contract terms to fill the CISG's gaps**: set out the inspection and notice period (EXP-INSP-01), the remedies (EXP-WAR-01) and the liability cap (EXP-LIA-01). The CISG allows the parties to exclude or vary its provisions by agreement (CISG §6).
- walk_away: The governing law is foreign law, and the courts of a foreign country are also given exclusive jurisdiction. → R4, E6
- mirror: IMP-LAW-01
- why: Taiwan is not a party to the CISG, but when the buyer is in a contracting state and the dispute is heard in a contracting state, the CISG may still apply to our contract. If this isn't written clearly, the two sides will first fight a round over "which law applies".
- law: TW-115 · TW-116 · TW-117 · TW-21
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-DISP-01 · Dispute resolution
- dimension: LAW
- position: Negotiate first for [FILL: 30] days; if that fails, arbitration in Taipei under the rules of the Chinese Arbitration Association, Taipei (CAA).
- fallback: Arbitration at the Singapore International Arbitration Centre or the Hong Kong International Arbitration Centre; when the buyer is in mainland China, consider Hong Kong. For small disputes (below [FILL: USD 50,000]), agree on a single arbitrator deciding on the documents.
- walk_away: Exclusive jurisdiction of the courts of the buyer's country, when we are the side likely to need to chase money. → R4, E6
- mirror: IMP-DISP-01
- why: As the seller, our most likely dispute is chasing payment, so choose a method whose **decision can be enforced where the buyer's assets are**. The Foreign Trade Act (貿易法) §26 also requires exporters and importers to resolve trade disputes by arbitration, mediation or settlement; the International Trade Administration can help contact the other side, but it is not a court.
- law: TW-113 · TW-21 · TW-119 · TW-120
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-GOV-01 · Selling to government agencies or state-owned enterprises
- dimension: COMP
- position: The other side will use the PCC's "Procurement of Goods model contract", which usually cannot be changed. Our job is to compare before bidding: what obligations the model contract adds beyond our terms (liquidated damages for delay, warranty deposit, acceptance procedure, performance bond), and to confirm that the supplier can bear them.
- fallback: —
- walk_away: Submitting bid documents without comparing first. → R5
- mirror: —
- why: Bidding is treated as accepting the tender documents. Finding out after winning that we can't meet the terms makes withdrawing very costly.
- law: TW-35
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

> **Substitution across jurisdictions:** Under non-Taiwan law, replace the warranty against defects under Civil Code §354 et seq. with the CISG or the sale of goods law of the buyer's country; under US state law, watch UCC §2-207 (battle of the forms) and §2-719 (limitation of remedies).

---

## Minimum standard: sales the sales team can sign on its own

When all of the following are met, it is `sell.export.our_terms`, approved by the Sales Manager within the amount authority:
- Our PI or sales confirmation is used, with our General Terms of Sale attached, **without a single word changed**;
- The trade term is FCA, FOB, CFR, CIF, CPT or CIP;
- The payment method is within the approved credit limit, or is prepayment or a sight L/C;
- Every item on the screening checklist passes, with no red flags;
- The buyer has not attached any other terms.

If any item is not met, send it to the Legal Point Person.

---

*Drafted by AI. Not legal advice.*
