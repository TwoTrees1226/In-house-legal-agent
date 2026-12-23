---
translation_of: zh-TW
file: playbook/distribution-appoint-sell
contract_type: Appointing overseas distributors, agents and commission agents
posture: sell
decision_type: sell.channel.appoint
pack: trade-tw@0.1.0
language: en
---

# Playbook: Appointing Distributors and Agents (Supplier Side)

This is a trading company **handing its own products, or a brand it represents, to someone else to sell**. The risk is not in any single deal but in **the relationship itself**: granting exclusivity to the wrong party, tying our own hands, and finding out only when we want to switch partners that it will cost us compensation.

First work out which kind of party the counterparty is. The three have different legal effects:

| Role | Who buys the goods and carries the inventory | Who contracts with the end customer | Common risks |
|---|---|---|---|
| Distributor | The distributor buys outright from us | The distributor | Exclusivity and minimum purchase commitments; resale price restrictions |
| Agent | Us | Us (the agent acts in our name) | The agent makes commitments for us that we don't know about; termination compensation |
| Commission agent / finder | Us | Us | Unclear commission scope; commission paid to an unrelated third-party account |

**Every row is `state: template`.**

---

### DSA-TERR-01 · Territory and exclusivity
- dimension: TERM
- position: Non-exclusive; the territory is stated as a list of countries; we keep the right to sell directly to [FILL: key accounts, government, online channels].
- fallback: Exclusive, but conditional on meeting the minimum purchase commitment in DSA-MIN-01; if it is not met, we may switch to non-exclusive or terminate, without compensation. The exclusive period does not exceed the R3 cap.
- walk_away: Unconditional exclusivity, a term longer than the R3 cap, or restrictions on our sales in other territories at the same time. → R3
- mirror: DTK-EXCL-01
- why: Exclusivity is the most valuable bargaining chip we hold. Without a minimum purchase commitment behind it, exclusivity just locks the market up for someone who isn't trying.
- law: TW-29
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DSA-MIN-01 · Minimum purchase commitment and performance
- dimension: TERM
- position: Minimum annual purchase amount [fill in]; if less than [FILL: 80]% is reached, we may cancel exclusivity or terminate.
- fallback: No minimum in the first year; it applies from the second year.
- walk_away: —
- mirror: DTK-MIN-01
- why: This is the other half of DSA-TERR-01.
- law: —
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DSA-PRICE-01 · Resale price
- dimension: PRICE
- position: We may **recommend** a retail price; we do not agree that the distributor must resell at a set price, and we do not stop supply or apply pressure when the distributor cuts prices.
- fallback: —
- walk_away: The contract says "the distributor may not sell below a certain price", and the law of the destination or of Taiwan prohibits restricting resale prices.
- mirror: DTK-PRICE-01
- why: The Fair Trade Act (公平交易法) §19 in principle prohibits a business from restricting the price at which its trading counterparty resells goods (unless there are justifiable reasons); many countries have similar rules. If this clause is wrong, we are the ones who get fined.
- law: TW-123
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DSA-TM-01 · Trademarks, brand and local registrations
- dimension: IP
- position: Trademark rights belong to us or the brand owner; the distributor may use them only during the term and within the territory; **the distributor may not apply in its own name for the same or a similar trademark, domain name or social media account in the territory**; local product registrations and licences are applied for in our name or in the name of a person we designate; on termination, the distributor transfers all registrations and accounts within [FILL: 30] days.
- fallback: Where local regulations require registration in a local company's name, sign a separate agreement under which the distributor holds them as a trustee and transfers them unconditionally on termination.
- walk_away: The local trademark or licence is registered in the distributor's name, with no transfer agreement. → R2
- mirror: DTK-TM-01
- why: This is the most common disaster in appointing a distributor: the distributor registers the trademark first, or holds the product licence, so that when we change partners the new distributor cannot import. Register the trademark locally first, then talk distribution.
- law: TW-108 · TW-125
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DSA-TERM-01 · Term, termination and post-termination compensation
- dimension: TERM
- position: Fixed term of [FILL: 1–2] years, with no automatic renewal or one automatic renewal; either party may decline to renew with [FILL: 90] days' notice, **without paying any compensation**; after termination, the distributor may sell off its inventory within [FILL: 90] days, or we buy back saleable inventory at its purchase price.
- fallback: No compensation on termination for cause; on early termination without cause, compensation is capped at the average gross profit of the past [FILL: 6] months.
- walk_away: Termination requires uncapped "goodwill compensation", or the governing law is that of a country with mandatory compensation rules for agents and the amount has not been assessed. → R1, R3
- mirror: OEM-EOL-01
- why: Under the Taiwan Civil Code (民法) provisions on commercial agents (§558 et seq.), an engagement without a fixed term may be terminated at any time, but three months' notice must be given (§561), and there is no mandatory goodwill compensation. **Article 17 of the EU Commercial Agents Directive (86/653/EEC)**, by contrast, requires the agent to be indemnified or compensated when the agency ends, and this cannot be excluded in advance; the Middle East and other regions have similar rules. Before appointing an agent in the EU or the Middle East, know how much the worst case will cost.
- law: TW-122 · TW-124
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DSA-AGENT-01 · The agent's authority
- dimension: LIA
- position: The agent may only solicit and refer business; **it has no authority to sign contracts, collect payment, change prices or commit to specifications in our name**; every transaction is confirmed by us.
- fallback: For orders under [FILL: amount] on our standard terms, the agent may accept on our behalf.
- walk_away: The agent may sign contracts on our behalf generally.
- mirror: —
- why: What an agent promises to others may well be our promise. Spell out the scope of the agent's authority and make sure buyers know it.
- law: TW-122
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DSA-COMM-01 · Commission and payee
- dimension: PAY
- position: Commission is earned only **after we actually receive payment for the goods**; it is paid only to an account in the agent's own name, opened in the agent's own country; no cash, and no payments to third parties or third-country accounts; the agent warrants that no part of the commission will be passed to the buyer's employees or to public officials.
- fallback: —
- walk_away: A request to pay commission to a third party or third-country account unrelated to the agent, or to pay in cash. → S2
- mirror: —
- why: Commission paid to a third-country account is what bribery and money laundering most commonly look like. An unusual payment instruction is a reason to stop first.
- law: TW-112
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DSA-COMP-01 · Export controls and re-export
- dimension: COMP
- position: The distributor complies with the export control and sanctions rules of Taiwan and the destination; **it may not resell the products outside the territory or to sanctioned persons**; at our request it provides end-use and end-user information.
- fallback: —
- walk_away: The distributor refuses any re-export restriction, and the products are Strategic High-Tech Commodities (SHTC) or may be put to military use. → S1
- mirror: EXP-COMP-01
- why: If the distributor re-exports to a controlled destination, we may be liable too (Foreign Trade Act (貿易法) §27).
- law: TW-110 · TW-112
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DSA-STOCK-01 · Inventory, warranty and returns
- dimension: SLA
- position: Goods the distributor has bought outright are not returnable except for defects; defects are handled under EXP-WAR-01; any extra warranty the distributor gives its end customers is at the distributor's own cost.
- fallback: For the first batch of a new product launch, accept exchanges of up to [FILL: 10]%.
- walk_away: The distributor may return unsold goods unconditionally (which is in substance consignment).
- mirror: DTK-STOCK-01
- why: Unconditional returns mean we carry all the inventory risk, without the control we would have under consignment.
- law: TW-101
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

---

## When it must go to the Legal Point Person

- Any grant of exclusivity;
- The counterparty asks for termination compensation, or the agent is in the EU, the Middle East or Latin America;
- A local trademark or licence is to be registered in the counterparty's name;
- The commission payee or payment method is unusual.

---

*Drafted by AI. Not legal advice.*
