---
translation_of: zh-TW
file: playbook/distribution-take-buy
contract_type: Taking distribution or agency rights for a foreign brand in Taiwan
posture: buy
decision_type: buy.channel.take
pack: trade-tw@0.1.0
language: en
---

# Playbook: Taking Distribution or Agency Rights (Distributor Side)

This is a trading company **becoming the Taiwan representative of a foreign brand**. The contract is usually the brand owner's form and there is little room to negotiate, but a few points decide whether the business can last: **can the brand owner take back, at will, the market we paid to build; and if it does, what happens to the inventory, registrations and customers we hold?**

**Every row is `state: template`.**

---

### DTK-TERM-01 · Term and termination
- dimension: TERM
- position: An initial term of at least [FILL: 3] years (long enough to recover market development costs); the brand owner may terminate only for our material breach not cured within [FILL: 60] days; non-renewal requires [FILL: 6–12] months' notice.
- fallback: If the term is shorter, then when the brand owner declines to renew or terminates without cause, it buys back our inventory and compensates the market development costs we have spent and not yet recovered (marketing, certification, registration).
- walk_away: The brand owner may terminate without cause on 30 days' notice, while we must first spend heavily on certification or registration. → R3
- mirror: DSA-TERM-01
- why: Taiwan law has no mandatory compensation on termination of a distributorship. Only the contract can protect us.
- law: TW-122
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DTK-EXCL-01 · Exclusivity and direct sales by the brand owner
- dimension: TERM
- position: Exclusive for Taiwan (and [FILL: other territories]); the brand owner does not sell directly, does not appoint other distributors, and does not sell directly to Taiwan buyers through cross-border e-commerce.
- fallback: Non-exclusive, but the brand owner pays us a commission of [FILL: %] on its direct sales in Taiwan.
- walk_away: We carry a minimum purchase commitment without exclusivity.
- mirror: DSA-TERR-01
- why: A minimum purchase commitment is what we give in exchange for exclusivity; taking on the obligation without the exclusivity is one-sided risk.
- law: TW-29
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DTK-MIN-01 · Minimum purchase commitment
- dimension: TERM
- position: None in the first year; after that, based on [FILL: 80]% of the previous year's actual volume, negotiated by both parties each year; the only consequence of missing it is that the brand owner may cancel exclusivity — **it is not a breach and no shortfall is payable**.
- fallback: A fixed minimum, reduced accordingly when the market declines because of regulation, a pandemic or the brand owner's own supply problems.
- walk_away: Missing the minimum triggers "shortfall damages" or a "penalty calculated on unpurchased volume", in an amount above the R3 threshold. → R3
- mirror: DSA-MIN-01
- why: Once the minimum becomes "take or pay", we are carrying the market risk for the brand owner.
- law: TW-04
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DTK-TM-01 · Who holds Taiwan registrations, licences and accounts
- dimension: IP
- position: The brand owner is responsible for trademark registration in Taiwan; for product registrations, licences, inspection certificates and import documents obtained in our name, on termination the brand owner or the new distributor must acquire them from us **for reasonable consideration**, or the brand owner pays our application costs.
- fallback: Registrations are applied for in the brand owner's name (or its Taiwan subsidiary's) from the start, with us acting only as the filing agent, and the brand owner pays the filing fees.
- walk_away: We obtain all registrations at our own cost and must transfer them free of charge on termination, and the brand owner may terminate at any time.
- mirror: DSA-TM-01
- why: For the brand owner this is protection; for us it is our only bargaining chip if we are terminated. Both sides know this, so settle it in the contract up front.
- law: TW-107 · TW-125
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DTK-PRICE-01 · Price and resale price
- dimension: PRICE
- position: Purchase price changes need [FILL: 90] days' notice and do not affect confirmed orders; we set our own resale prices.
- fallback: The brand owner provides a suggested retail price, which we take into account.
- walk_away: The brand owner sets a minimum resale price and reserves the right to stop supply if we cut prices.
- mirror: DSA-PRICE-01
- why: Restricting resale prices is in principle unlawful in Taiwan (Fair Trade Act (公平交易法) §19), and we may be the party that is fined or pressed to go along. This clause protects both sides; it is not a concession.
- law: TW-123
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DTK-PL-01 · Product liability, recalls and the brand owner's indemnity
- dimension: LIA
- position: The brand owner is responsible for defects in the product's design, manufacture and labelling, and indemnifies us against third-party claims and recall costs arising from them; the brand owner carries product liability insurance and names us as an additional insured.
- fallback: The indemnity is capped at the brand owner's product liability insurance limit.
- walk_away: The brand owner takes no product liability, or requires us to indemnify it.
- mirror: IMP-PL-01
- why: In Taiwan we are the importer, and Consumer Protection Act (消費者保護法) §9 makes us liable to consumers in the same way as the manufacturer.
- law: TW-104 · TW-105 · TW-106
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DTK-STOCK-01 · Inventory after termination
- dimension: TERM
- position: The brand owner buys back all saleable inventory held at termination at our purchase price (plus freight and duties); or we may keep selling for [FILL: 12] months.
- fallback: Buy-back only of inventory received in the last [FILL: 6] months.
- walk_away: After termination we may no longer sell, and the brand owner does not buy back.
- mirror: DSA-STOCK-01
- why: Inventory is the largest real loss on termination.
- law: —
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DTK-WAR-01 · Warranty and after-sales service
- dimension: SLA
- position: The brand owner's warranty is at least equal to the warranty we give Taiwan customers; parts and replacements during the warranty period are supplied free; for warranty repairs we handle on its behalf, the brand owner pays labour costs.
- fallback: The brand owner supplies parts; we bear labour, which is built into the purchase price.
- walk_away: The brand owner does not supply warranty parts, and our warranty obligations to Taiwan consumers cannot be excluded.
- mirror: IMP-WAR-01
- why: Towards Taiwan consumers, warranty responsibility sits with us, and we cannot escape it by saying "it's a foreign brand".
- law: TW-101 · TW-02
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DTK-LAW-01 · Governing law and dispute resolution
- dimension: LAW
- position: Taiwan law; arbitration in Taipei under the Chinese Arbitration Association, Taipei (CAA).
- fallback: The law of the brand owner's country, but with arbitration in Singapore or Hong Kong.
- walk_away: Exclusive jurisdiction of the courts of the brand owner's country, while the rights we would need to enforce, such as termination compensation and inventory buy-back, are all in the contract. → R4
- mirror: —
- why: When we take on agency rights, we are the party most likely to need to chase money (inventory buy-back, cost compensation), so choose a route that can be enforced where the brand owner's assets are.
- law: TW-21 · TW-119 · TW-120
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

---

*Drafted by AI. Not legal advice.*
