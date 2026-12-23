---
translation_of: zh-TW
file: playbook/import-purchase-buy
contract_type: Import and domestic purchasing (our purchase orders, General Terms of Purchase, the supplier's terms of sale)
posture: buy
decision_type: buy.purchase.our_terms / buy.purchase.negotiated
pack: trade-tw@0.1.0
language: en
---

# Playbook: import and domestic purchasing (buyer)

This is the mirror of `export-sale-sell.md`. **Our position in purchase contracts has to support the promises we make in sales contracts.** First ask: who will these goods finally be sold to, and what have we promised them? Then look back at what the supplier has given us.

An importer also has one extra role: **under Taiwan law, you are the manufacturer** (Consumer Protection Act (消費者保護法) §9; Civil Code (民法) §191-1 IV).

**Every row is `state: template`.**

---

### IMP-FORM-01 · Whose terms count
- dimension: LAW
- position: Print on every purchase order: "This purchase is governed by the Buyer's General Terms of Purchase; other terms on the supplier's quotation, PI or invoice do not apply unless the Buyer agrees in writing." For a new supplier's first transaction, get the General Terms of Purchase signed and returned.
- fallback: If the supplier insists on its terms of sale, send it to `buy.purchase.negotiated`, and compare three rows in particular: IMP-INSP-01, IMP-WAR-01 and IMP-LIA-01.
- walk_away: The supplier's PI says "payment by the buyer is deemed acceptance of these terms", and we paid the deposit without reading it.
- mirror: EXP-FORM-01
- why: The same trap as on the sales side, in the opposite direction. Paying a deposit is often the act of "acceptance".
- law: TW-23 · TW-100 · TW-116
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-INCO-01 · Trade terms
- dimension: SLA
- position: **Align** with the trade terms on our sales side: if we sell FOB a Taiwan port, buy FOB or FCA the port of shipment and arrange transport and insurance ourselves, so that risk passes at a point we can control.
- fallback: CIF/CIP to a Taiwan port, insured by the supplier, but require the policy to name us as the insured or to be transferable by endorsement, insured at 110%.
- walk_away: We sell DDP or DAP but buy EXW, so all the transport, customs clearance and risk in between sit with us, and none of it was priced into the quotation.
- mirror: EXP-INCO-01
- why: When the trade terms on the buying and selling ends don't match, the leg in between is our own exposure. This is where triangular trade most often gets the numbers wrong.
- law: TW-118 · TW-103
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-INSP-01 · Our inspection and notice period
- dimension: SLA
- position: Quantity and visible defects: notice within [FILL: 30] days after arrival; hidden defects: notice within [FILL: 14] days after discovery, and no later than [FILL: 24] months after arrival. **The notice period must be at least as long as in EXP-INSP-01, plus the time we need to pass the goods on.**
- fallback: The outer limit for hidden defects matches the warranty period in IMP-WAR-01.
- walk_away: The supplier's terms say "passing pre-shipment inspection is deemed final acceptance", while what we promised the buyer is inspection after arrival.
- mirror: EXP-INSP-01
- why: Under the Taiwan Civil Code, we must inspect promptly and notify immediately, or we are deemed to have accepted the goods (Civil Code §356); the right to terminate or reduce the price lapses six months after notice (Civil Code §365). Yet our buyer may have two years (CISG §39). If this isn't written clearly, we are caught in the middle.
- law: TW-101 · TW-102 · TW-117
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-WAR-01 · Supplier's quality warranty
- dimension: SLA
- position: Warranty of conformity with the specifications, the samples signed off by both sides, and the mandatory regulations and standards of the place of import; for [FILL: 24] months after arrival. Remedies include replacement, refund, and compensation for reasonable costs we incur towards our downstream customers as a result.
- fallback: A period no shorter than EXP-WAR-01 plus [FILL: 3] months for passing the goods on.
- walk_away: A warranty only that the goods "conformed to specifications when they left the factory", for a period shorter than the warranty we give the buyer.
- mirror: EXP-WAR-01
- why: The warranty we give downstream, minus the warranty the supplier gives us, is the gap the company pays for out of its own pocket.
- law: TW-101 · TW-05
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-LIA-01 · Supplier's liability cap
- dimension: LIA
- position: No cap; or a cap of at least [FILL: 200]% of the order value, with product liability, IP infringement and regulatory breaches not subject to the cap.
- fallback: Cap at the order value, with product liability separately capped at the supplier's product liability insurance (get a copy of the policy, with us added as an insured).
- walk_away: A cap lower than the cap we give downstream (EXP-LIA-01), with no insurance to cover the gap.
- mirror: EXP-LIA-01
- why: This is the other side of EXP-LIA-01: we limit our liability downstream, and limit the supplier's as little as possible upstream.
- law: TW-05 · TW-01
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-PL-01 · Product liability, insurance and recalls
- dimension: LIA
- position: The supplier indemnifies us for compensation and recall costs we bear towards consumers or third parties because of product defects; the supplier takes out product liability insurance with cover of [FILL: USD ____], with us as an additional insured. We also take out our own product liability insurance.
- fallback: Get only the indemnity promise, and we take out the insurance.
- walk_away: Importing goods that will be sold directly to consumers when neither we nor the supplier has product liability insurance. → R1
- mirror: OEM-RECALL-01
- why: A business that imports goods is treated as the designer, producer and manufacturer of those goods and is liable without fault (Consumer Protection Act §7, §9); where goods are found to endanger consumer safety, they must be recalled immediately (Consumer Protection Act §10). A foreign supplier's indemnity promise is hard to enforce; insurance is what actually pays.
- law: TW-104 · TW-105 · TW-106
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-CON-01 · Imported goods sold directly to consumers
- dimension: COMP
- position: Confirm that the supplier's warranty and spare-parts supply can support our warranty and return/exchange promises to consumers. For household appliances, use the warranty and repair terms of the "model standard-form contract for the sale of electrical appliances" as the baseline of what consumers expect.
- fallback: —
- walk_away: We promise consumers warranty and repairs, but the supplier won't provide spare parts or technical information.
- mirror: —
- why: Consumer-facing terms are regulated by the Consumer Protection Act and cannot be excluded by standard-form terms. Upstream terms have to support our statutory liability downstream.
- law: TW-104 · TW-02
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-COMP-01 · Import compliance: inspection, labelling, origin
- dimension: COMP
- position: The supplier warrants that the goods meet Taiwan's mandatory requirements for import and sale, and provides the required documents before shipment: test reports, ingredient lists, certificates of origin, and the information needed for labelling. Fines and costs of return shipment or destruction caused by document errors are borne by the supplier.
- fallback: The supplier is responsible only for providing documents; we are responsible for judging compliance.
- walk_away: The goods require a permit or inspection (commodities subject to mandatory inspection, food, cosmetics, medical devices and the like), and we don't know who is responsible for applying. → R5
- mirror: —
- why: In Taiwan, the importer is the one who deals with customs and the competent authorities. A wrong declaration of origin may trigger anti-dumping duties or import restrictions on particular countries.
- law: TW-107 · TW-114
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-IP-01 · Warranty against IP infringement
- dimension: IP
- position: The supplier warrants that the goods, packaging and labelling do not infringe any third party's patents, trademarks or copyrights; if we are pursued for infringement, the supplier handles the defence and pays the damages.
- fallback: Warranty of non-infringement only in Taiwan and [FILL: main sales regions].
- walk_away: When producing to specifications we provided, the supplier requires us to take full responsibility, even though the specifications in fact came from the supplier.
- mirror: —
- why: An importer selling infringing goods may be pursued directly by the rights holder in Taiwan; an infringement claim meets E5.
- law: TW-108
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-LD-01 · Late delivery
- dimension: REF
- position: For each week of delay, deduct [FILL: 1]% of the order value, capped at 10%; if delivery is more than [FILL: 30] days late, we may terminate and recover the deposit.
- fallback: The liquidated damages rate matches EXP-LD-01.
- walk_away: We owe the buyer liquidated damages for delay, but the supplier owes us none.
- mirror: EXP-LD-01
- why: Back-to-back.
- law: TW-04
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-FM-01 · Force majeure
- dimension: FM
- position: Force majeure events must be listed, and do not include the supplier's own raw material shortages, labour disputes, or rises in exchange rates or costs.
- fallback: Accept the supplier's list, but require written notice with proof within [FILL: 7] days after the event.
- walk_away: Force majeure includes "rising costs" or "delays by the supplier's own suppliers".
- mirror: EXP-FM-01
- why: The wider the supplier's force majeure list, the less anyone shares our liability to the buyer for delay.
- law: TW-111
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-PRICE-01 · Price and exchange rates
- dimension: PRICE
- position: The price is fixed once the order is confirmed, and is not adjusted for raw materials, freight or exchange rates.
- fallback: Any price adjustment must follow a formula and an index, and give us the right to cancel the unshipped part.
- walk_away: The supplier can change the price on its own, while our price to the buyer is fixed.
- mirror: EXP-PRICE-01
- why: Back-to-back: floating upstream and fixed downstream puts the risk on us.
- law: —
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-PAY-01 · Prepayment and deposits
- dimension: PAY
- position: New suppliers: a deposit of no more than [FILL: 30]%, with the balance paid against a copy of the bill of lading; or open a letter of credit.
- fallback: When prepayment exceeds 30%, require a bank performance guarantee or advance payment guarantee.
- walk_away: A new supplier demands full prepayment, the amount exceeds the S2 threshold, and there is no guarantee of any kind. → S2
- mirror: PAY-DEP-01
- why: Prepayment is open-account credit we give the supplier. See `payment-lc.md`.
- law: TW-25
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-LAW-01 · Governing law
- dimension: LAW
- position: The law of the Republic of China (Taiwan), excluding the CISG; or the same law chosen in EXP-LAW-01.
- fallback: The law of the supplier's country, but with the inspection notice period, warranty period and liability cap set out in the contract terms (see the rows above).
- walk_away: Exclusive jurisdiction of the courts of the supplier's country. → R4, E6
- mirror: EXP-LAW-01
- why: Ideally the buying and selling ends are governed by the same law; at the very least, the time limits at both ends should be the same.
- law: TW-115 · TW-116
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-DISP-01 · Dispute resolution
- dimension: LAW
- position: Chinese Arbitration Association, Taipei (CAA), arbitration in Taipei.
- fallback: Arbitration in Singapore or Hong Kong; when the supplier is in mainland China, consider arbitration in Hong Kong.
- walk_away: Exclusive jurisdiction of the courts of the supplier's country. → R4, E6
- mirror: EXP-DISP-01
- why: When we are the buyer, the most likely disputes are quality claims and refunds. Choose a forum whose decision can be enforced where the supplier's assets are.
- law: TW-21 · TW-119 · TW-120
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

---

*Drafted by AI. Not legal advice.*
