---
translation_of: zh-TW
file: playbook/supplier-purchase-buy
contract_type: Purchasing, contract manufacturing (OEM/ODM), consignment
posture: buy
decision_type: buy.supplier
pack: ecommerce-tw@0.1.0
language: en
public_model: None. For import/export purchasing, use the import/export trade pack alongside this one; for intellectual property issues in contract manufacturing, refer to the manufacturing pack
written_by: Claude (AI)
---

# Playbook: Purchasing, contract manufacturing, consignment

An e-commerce business sells goods to consumers, and when a product goes wrong, the consumer comes to us. The Consumer Protection Act (消費者保護法) imposes no-fault product liability: the manufacturer is liable, distributors are jointly liable, and **a business that imports goods is deemed the manufacturer** (articles 7 to 9 of the Consumer Protection Act, EC-13). So the most important thing in a purchasing contract is not price but **whether we can go back to the supplier when something goes wrong**.

**Every row is `state: template`.**

---

### SUP-COMP-01 · Warranty of product legality
- dimension: COMP
- position: The supplier warrants that the goods comply with Taiwan regulations (product inspection, labelling, ingredients, permits or registration) and provides inspection reports and permit documents; where the goods do not comply, the supplier bears delisting, returns and fines.
- fallback: At a minimum, the supplier provides inspection reports, and we are responsible for labelling.
- walk_away: Regulated categories (food, cosmetics, medical devices, electrical appliances) where permit or inspection documents cannot be provided. → R5
- why: We, as the ones who list the goods, are the ones who get fined and delisted (EC-33, EC-36).
- law: EC-33 · EC-36
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### SUP-LIA-01 · Product liability and insurance
- dimension: LIA
- position: Where a product defect causes harm to consumers, the supplier compensates us and reimburses what we pay to consumers; the supplier carries product liability insurance naming us as an additional insured.
- fallback: The supplier's indemnity is capped at [FILL: 2] times one year's purchases, with no cap for personal injury.
- walk_away: The supplier is fully exempt from product liability. → R1
- why: We cannot exclude our liability to consumers; the only option is to pass the risk back in the purchasing contract.
- law: EC-13
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### SUP-RECALL-01 · Delisting and recall
- dimension: FM
- position: When a safety concern is found, the supplier cooperates with the investigation within [FILL: 48] hours, provides batch data, and bears the cost of the recall.
- fallback: —
- walk_away: —
- why: The speed of a recall decides the size of the incident; negotiating cooperation only once something has happened is too late. When this happens, E7 is triggered as well.
- law: EC-13
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### SUP-QA-01 · Acceptance and notice of defects
- dimension: SLA
- position: We sample-inspect within [FILL: 14] days of receipt; hidden defects can be claimed by giving notice once discovered; if the defect rate exceeds [FILL: 2]%, we may return the whole batch.
- fallback: Notice of obvious defects within 7 days of receipt.
- walk_away: "Receipt is deemed acceptance" with no exception for hidden defects.
- why: In a sale the buyer has a duty to inspect and give notice, and failing to give notice in time may be deemed acceptance (article 356 of the Civil Code (民法), EC-42); so the period must be written to be workable.
- law: EC-42
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### SUP-IP-01 · Intellectual property and counterfeits
- dimension: IP
- position: The supplier warrants that the goods do not infringe anyone's trademarks, patents or copyright, and bears the costs and losses of infringement disputes.
- fallback: —
- walk_away: Goods of unclear origin with a high risk of being counterfeit, for which no licence or proof of origin can be provided.
- why: A platform that receives an infringement complaint delists the goods straight away (`marketplace-seller.md` MKT-IP-01).
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### SUP-OEM-01 · Contract manufacturing: ownership of designs, moulds and formulas
- dimension: IP
- position: Designs, moulds, formulas and packaging that we provide or pay to develop belong to us; the manufacturer may not produce identical or similar goods for others; moulds and documents are returned when the contract ends.
- fallback: The moulds belong to the manufacturer, but we have the right to buy them back at residual value and move them to another factory.
- walk_away: Designs and formulas belong to the manufacturer, or we cannot switch factories. → R2
- why: If you cannot switch factories, the brand is tied to the manufacturer.
- law: EC-43
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### SUP-MOQ-01 · Minimum order quantity and exclusivity
- dimension: TERM
- position: Minimum order quantity is counted per order, with no annual minimum commitment; the supplier is not given exclusive supply rights.
- fallback: Annual minimum commitment of no more than [FILL: NT$ ____], which can be carried over to the next year.
- walk_away: An annual minimum commitment above the R3 threshold, or a commitment not to buy from other suppliers. → R3
- why: E-commerce sales volumes swing widely, and a minimum commitment that does not sell becomes inventory.
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### SUP-DEL-01 · Delivery dates and delay
- dimension: SLA
- position: Liquidated damages for late delivery of [FILL: 0.1]% of the batch price per day, capped at [FILL: 10]%; if the delay exceeds [FILL: 30] days, we may cancel that batch.
- fallback: Only a right to cancel, no liquidated damages.
- walk_away: —
- why: We have promised consumers a shipping time (CON-DEL-01), so a supplier's delay is our breach.
- law: EC-40
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### SUP-CONS-01 · Consignment
- dimension: PAY
- position: Consigned goods are owned by the supplier; we are liable only for intent or gross negligence while holding them; unsold goods are returned or collected by the supplier within [FILL: 30] days after the contract ends.
- fallback: —
- walk_away: We bear all loss and expiry of consigned goods.
- why: Consignment looks as if it has no purchase cost, but the holding risk and expired goods stay with us.
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### SUP-LAW-01 · Governing law and jurisdiction
- dimension: LAW
- position: Laws of the Republic of China (Taiwan); Taiwan courts.
- fallback: Where a foreign supplier asks for its own country's law, agree on arbitration in Taiwan instead.
- walk_away: Foreign law and a foreign court, and we have no presence there at all. → R4
- why: For foreign suppliers, also use the trade terms and payment positions in the import/export trade pack.
- law: EC-45
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —
