---
translation_of: zh-TW
file: playbook/oem-quality-buy
contract_type: OEM/ODM contract manufacturing, quality agreements, tooling/moulds
posture: buy
decision_type: buy.oem_quality
pack: trade-tw@0.1.0
language: en
---

# Playbook: contract manufacturing, quality agreements and tooling (buyer)

When a trader has a factory manufacture for it, the three most common ways it gets burned are: **the sample was great but the bulk order is different; we paid for the moulds but the factory says they're its own; and once production is running, the factory sells straight to our customers.** This playbook addresses those three things.

**Every row is `state: template`.**

---

### OEM-SPEC-01 · Specifications and golden sample
- dimension: SLA
- position: Specifications, drawings and a "golden sample" signed by both sides, in three sets, one kept by each side and one by the inspection body; where the specifications and the sample conflict, [FILL: the specifications] prevail.
- fallback: Where there is only a golden sample and no written specifications, fill the gap with photos and measurement records.
- walk_away: Only photos in an email, with nothing signed off.
- mirror: EXP-WAR-01
- why: The first question in any quality dispute is always "conform to what?". Without a golden sample, there is no standard.
- law: TW-101 · TW-05
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### OEM-AQL-01 · Pre-shipment inspection and acceptance
- dimension: SLA
- position: Before shipment, we or a third-party inspection body we appoint carry out sampling inspection under [FILL: AQL standard and level]; **passing pre-shipment inspection is not final acceptance**, and after arrival we keep the inspection and notice rights in IMP-INSP-01.
- fallback: Passing pre-shipment inspection counts as acceptance of quantity and appearance, but not of hidden defects.
- walk_away: Passing pre-shipment inspection is final acceptance, and we lose all claims for defects.
- mirror: IMP-INSP-01
- why: Sampling only sees what gets sampled. Treating it as final acceptance means giving up protection against hidden defects.
- law: TW-101 · TW-102
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### OEM-CHG-01 · Notice of changes
- dimension: CHG
- position: The factory gives written notice at least [FILL: 60] days before changing raw materials, component suppliers, processes or production location, and gets our written consent; losses caused by changes made without consent are borne by the factory.
- fallback: Consent is needed only for changes that affect the specifications or regulatory certifications; other changes need notice only.
- walk_away: The factory can change anything on its own.
- mirror: —
- why: The most common reason the bulk order differs from the sample is that the factory switched materials. A material switch can also invalidate test results or certifications we have already obtained.
- law: —
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### OEM-TOOL-01 · Ownership of moulds and fixtures
- dimension: IP
- position: Moulds and fixtures we pay for or share the cost of belong to us; the factory may use them only to produce our orders; the factory must insure, maintain and mark them as our company's property; when we ask, it returns them within [FILL: 14] days.
- fallback: For moulds paid for by amortisation, ownership passes to us once amortisation is complete; during amortisation, the factory still may not use them for anyone else's orders.
- walk_away: We paid the mould fee but ownership belongs to the factory, or nothing is written down. → R2
- mirror: —
- why: Moulds are the biggest obstacle when switching factories. Without a written agreement, a "mould fee" is easily read as a one-off development fee rather than the purchase of the moulds.
- law: TW-109
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### OEM-IP-01 · Designs, improvements and brand
- dimension: IP
- position: Rights in the designs, drawings, specifications and brands we provide, and in improvements the factory makes based on them, belong to us; the factory may not apply for related patents or trademarks.
- fallback: The factory's own pre-existing technology stays the factory's, but it licenses us to use it free of charge for this product.
- walk_away: For an ODM product, the factory keeps all design rights and can sell the same design to anyone, while we intend to sell exclusively under our own brand in our market.
- mirror: DSA-TM-01
- why: An ODM design belongs to the factory to begin with, and that is not the mistake; the mistake is believing we bought exclusivity.
- law: TW-108 · TW-109
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### OEM-NC-01 · No production for others, no direct contact with our customers
- dimension: CONF
- position: The factory may not use our moulds, designs or brand to produce for others; during the contract and for [FILL: 24] months after it ends, it may not sell the same product, directly or indirectly, to customers we introduced or shipped to.
- fallback: Restrict only the use of our moulds, designs and brand; handle the customer side with the non-circumvention clause in `nda-noncircumvention.md`.
- walk_away: —
- mirror: NDA-NC-01
- why: A trader's value lies in its relationships. Once the factory has the shipping address, it can contact the buyer directly.
- law: TW-28
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### OEM-RECALL-01 · Sharing the costs of recalls and quality incidents
- dimension: LIA
- position: Costs of recalls, replacement, notification, freight, testing and compensation caused by the factory are borne by the factory; we decide whether to recall.
- fallback: Costs are capped at the amount insured under the factory's product liability insurance.
- walk_away: The factory bears no recall costs at all.
- mirror: IMP-PL-01
- why: For the Taiwan market, the recall obligation is ours (Consumer Protection Act (消費者保護法) §10).
- law: TW-106
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### OEM-AUD-01 · Factory audits and social responsibility
- dimension: ETH
- position: We, or a third party we appoint, may audit the factory after giving advance notice; the factory complies with local labour, environmental and anti-bribery laws, and uses no forced labour or child labour.
- fallback: At most once a year, at our cost.
- walk_away: —
- mirror: —
- why: Buyers in Europe and the US increasingly ask for proof on forced labour and environmental matters in the supply chain. What we promise the buyer, we need to be able to get from further down the chain.
- law: —
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### OEM-EOL-01 · Discontinuation and last-time buy
- dimension: TERM
- position: The factory gives at least [FILL: 6] months' notice before discontinuing a product, and gives us a chance at a last-time buy; it continues to supply repair parts for [FILL: 12] months after termination.
- fallback: 3 months' notice before discontinuation.
- walk_away: The factory can discontinue at any time, while we have long-term supply commitments downstream.
- mirror: DSA-TERM-01
- why: Our supply commitments to distributors or customers need to be backed upstream.
- law: —
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

---

*Drafted by AI. Not legal advice.*
