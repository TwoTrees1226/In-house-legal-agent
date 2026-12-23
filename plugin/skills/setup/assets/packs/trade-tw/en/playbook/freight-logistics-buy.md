---
translation_of: zh-TW
file: playbook/freight-logistics-buy
contract_type: Freight forwarding, customs brokerage, warehousing and cargo insurance
posture: buy
decision_type: buy.logistics
pack: trade-tw@0.1.0
language: en
---

# Playbook: Logistics, Customs Brokerage and Insurance (Customer Side)

Logistics contracts are mostly the other side's standard terms, and they can't be changed. **The point is not to change the terms, but to know how low the liability cap is and then fill the gap with insurance.** If goods are lost at sea, the carrier by law usually pays only 666.67 SDR per package or 2 SDR per kilogram (whichever is higher); a container of electronic components may be compensated at only a small fraction of its value.

**Every row is `state: template`.**

---

### LOG-LIM-01 · Liability cap
- dimension: LIA
- position: Accept the statutory or convention liability cap, but **cover every shipment with cargo insurance under LOG-INS-01**; for high-value goods, declare the value on the bill of lading or consignment note.
- fallback: —
- walk_away: The goods are uninsured, we accept the carrier's or forwarder's liability cap, and the value of the goods exceeds [FILL: amount].
- mirror: —
- why: Maritime Act (海商法) §70 II: the carrier's liability for loss of or damage to goods is limited to 666.67 SDR per package or 2 SDR per kilogram, whichever is higher, unless the shipper declared the nature and value of the goods before loading and they were entered in the bill of lading. A freight forwarder's liability is governed separately by Civil Code (民法) §661 et seq. The cap can't be changed; what we can do is insure.
- law: TW-126 · TW-127
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### LOG-INS-01 · Cargo insurance
- dimension: LIA
- position: Insured by **the party that bears the risk**; when we bear the transit risk (for example on FCA, FOB or EXW imports, or CIF or CIP exports), insure on ICC (A) or equivalent clauses, for 110% of the invoice value, including strikes and war risks; name the policy beneficiary clearly.
- fallback: ICC (C) for low-value goods.
- walk_away: Under the trade term we bear the risk, but nobody has insured.
- mirror: EXP-INCO-01 · IMP-INCO-01
- why: The trade term decides when risk passes; whoever carries the risk carries the loss. Under Incoterms 2020, CIF only requires the seller to insure on ICC (C), while CIP requires ICC (A); a buyer that wants more cover must agree it separately.
- law: TW-118 · TW-129
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### LOG-NOTICE-01 · Deadline for notice of cargo damage
- dimension: SLA
- position: If visible damage is found on receipt, **note it on the delivery receipt on the spot**; for damage that isn't apparent, give written notice to the carrier **within three days** of receipt; notify the insurer and the surveyor at the same time. Build both deadlines into the receiving process.
- fallback: —
- walk_away: —
- mirror: IMP-INSP-01
- why: Maritime Act §56: if no written notice is given on receipt, the goods are presumed delivered as described in the bill of lading; where damage is not apparent, notice must be given within three days of taking delivery; and if no suit is brought within one year from the day the goods are received, the carrier's liability is extinguished. Freight forwarding also has a short one-year limitation period (Civil Code §666). Missing these deadlines also affects the insurer's subrogation claim.
- law: TW-126 · TW-127
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### LOG-LIEN-01 · Lien and outstanding charges
- dimension: PAY
- position: The forwarder's lien is limited to the freight and charges for **that shipment**; it may not hold this shipment over our unpaid charges on other shipments.
- fallback: Accept a general lien, but we pay on time and keep reconciliation records of each shipment's charges.
- walk_away: —
- mirror: —
- why: A freight forwarder has a lien over the goods carried (Civil Code §662); standard terms often extend it to all outstanding charges, so a single dispute can hold up every shipment.
- law: TW-127
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### LOG-BROKER-01 · Customs declarations and their accuracy
- dimension: COMP
- position: The customs broker declares based on the information we provide; **the tariff classification, origin and value of the goods are declared only after we confirm them**; if the broker finds that information may be inaccurate, it must tell us before declaring. We keep every declaration and power of attorney.
- fallback: —
- walk_away: The customs broker may decide the tariff classification or origin on its own, and we only find out afterwards.
- mirror: —
- why: Penalties for incorrect declarations fall on the owner of the goods; appointing a customs broker does not release us. When exporting Strategic High-Tech Commodities (SHTC), the export permit number on the declaration is especially important.
- law: TW-110 · TW-114
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### LOG-RELEASE-01 · Release of goods and original bill of lading
- dimension: PAY
- position: On exports, the forwarder may release the goods to the buyer **only on our written release instruction** (telex release, original bill of lading or sea waybill); no telex release is issued and no original bill of lading is handed over before payment is received.
- fallback: —
- walk_away: The forwarder is nominated by the buyer and does not accept our release instructions.
- mirror: PAY-TERM-01
- why: For the seller, the bill of lading is the last line of protection. Goods released without the money received is one of the most common large losses for trading companies. On FOB exports the forwarder is often nominated by the buyer, so take particular care.
- law: TW-25 · TW-126
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### LOG-WH-01 · Warehousing
- dimension: LIA
- position: The warehouse operator is liable for loss or damage during storage; the warehouse carries fire insurance; the warehouse operator is responsible for stocktake discrepancies above [FILL: 0.5]%.
- fallback: Liability is capped at an agreed amount per kilogram or per package, and we take out our own inventory insurance.
- walk_away: The warehouse operator is not liable for any loss, and we have no inventory insurance.
- mirror: —
- why: The warehouse is where inventory is most concentrated, so work out the liability cap and the insurance carefully.
- law: TW-128
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### LOG-SAN-01 · Vessels, routes and sanctions
- dimension: COMP
- position: The forwarder may not use sanctioned vessels or shipowners, or tranship through sanctioned ports; where in doubt, it tells us first.
- fallback: —
- walk_away: —
- mirror: EXP-COMP-01
- why: If goods pass through a sanctioned port or vessel, banks may refuse to handle the related letter of credit (L/C) or remittance.
- law: TW-111 · TW-112
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

---

*Drafted by AI. Not legal advice.*
