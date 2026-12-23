---
translation_of: zh-TW
file: playbook/marketplace-seller
contract_type: E-commerce marketplace seller terms
posture: buy
decision_type: platform.join
pack: ecommerce-tw@0.1.0
language: en
public_model: None. No authority has published a model standard-form contract for platform-to-seller terms; the platform's consumer-facing terms remain subject to the mandatory provisions for online transactions (EC-07)
written_by: Claude (AI)
---

# Playbook: E-commerce marketplace seller terms

The seller terms of Shopee, momo, PChome, Coupang, Yahoo and similar platforms are almost always click-to-accept, non-negotiable, and changeable by the platform alone. So the question in this playbook is not "how do we change the terms" but:

1. **Whether to join** (and how much of our revenue to put on this platform);
2. **After joining, what to watch internally**, so that we do not first find out when we are suspended, have money deducted, or have our fees changed.

**Two common misunderstandings:**

- When we sell on a platform, the seller to the consumer is usually **us**, not the platform. The seven-day cancellation right, product labelling and advertising liability all sit with us.
- Platform return rules are often more generous than the law (for example, a longer inspection period, or refund before the goods come back). Joining means accepting them; this is a cost and must be factored into gross margin.

**Every row is `state: template`.**

---

### MKT-DEP-01 · Revenue concentration
- dimension: TERM
- position: No single platform accounts for more than [FILL: suggested 40]% of total revenue; above that, the CEO reviews backup channels once a quarter.
- fallback: When the cap is exceeded, at a minimum keep our own website able to take orders normally and keep members transferable.
- walk_away: The platform that brings most of our revenue requires exclusive listing or forbids us from running our own website. → R3
- why: The platform can change fees, change its algorithm or suspend us on its own. The deeper the dependence, the weaker our bargaining power. This is a business risk rather than a legal one, but it decides which other terms you can accept.
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### MKT-FEE-01 · Fees and unilateral changes
- dimension: PRICE
- position: Before joining, add up all fees (transaction fees, payment fees, campaign fees, advertising, logistics subsidies) into one effective rate; name one person to check platform announcements and seller-centre notices once a quarter.
- fallback: Where the platform can change its terms on its own, leave a X1 acceptance record under `platform_terms_carve_out` in `reserved.toml`; this does not trigger R3.
- walk_away: Fees can be adjusted without notice and with immediate effect, with no right to exit, and this platform accounts for more than half of revenue. → R3
- why: If no one watches the announcements, you are letting the platform decide your margin.
- law: EC-40
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### MKT-PAY-01 · Payouts, reserves and deductions
- dimension: PAY
- position: Confirm the payout cycle, the circumstances in which payouts can be withheld, the reserve percentage and its release period, and which fees or penalties the platform can deduct from payouts.
- fallback: The reserve has a cap and a release period, and is itemised on every payout statement.
- walk_away: The platform can withhold payouts indefinitely, or the withheld percentage has no cap. → R1
- why: Withheld payouts are frozen working capital; if the terms are unclear, all you can do when something goes wrong is wait.
- law: EC-40
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### MKT-SUS-01 · Suspension, delisting and appeals
- dimension: TERM
- position: Read carefully which violations lead to suspension, whether there is an appeal procedure and deadline, and how orders and payouts are handled during a suspension.
- fallback: Set up an internal "within 24 hours of a delisting" procedure: who receives the notice, who appeals, who notifies customers.
- walk_away: —
- why: Suspension usually comes without prior notice; only with a procedure in place will you not miss the appeal deadline.
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### MKT-DATA-01 · Buyer data
- dimension: COMP
- position: Buyer data the platform provides is used only for shipping and customer service on that order; it is not imported into our own marketing lists.
- fallback: To build a membership base, put an invitation in the parcel and let consumers register on our website and consent themselves.
- walk_away: Exporting platform buyer data for SMS or newsletter marketing. → R2
- why: Platform rules usually forbid it, and article 20 of the Personal Data Protection Act (個人資料保護法, PDPA) does not allow use beyond the original purpose (EC-20).
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### MKT-PAR-01 · Lowest price and price parity
- dimension: PRICE
- position: Do not accept a clause saying "prices on other channels may not be lower than on this platform."
- fallback: Accept only a price commitment for specific products during a specific campaign, with the period stated.
- walk_away: A lowest-price guarantee covering all products with no time limit. → R3
- why: A lowest-price guarantee ties your pricing on every channel to one platform; clauses like this may also raise concerns under the Fair Trade Act (公平交易法) (EC-30 · note in `jurisdictions/TW.md`).
- law: EC-30
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### MKT-IND-01 · Indemnifying the platform
- dimension: LIA
- position: We are responsible to the platform only for our own products and our own content (product pages, images).
- fallback: Accept the platform's standard indemnity clause, but confirm that product liability insurance covers it.
- walk_away: We must compensate the platform for "all losses," including those caused by the platform's own negligence. → R1
- why: Even with terms you cannot change, you need to know how much you are taking on; product liability insurance is the only part you can control.
- law: EC-13
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### MKT-IP-01 · Infringement complaints
- dimension: IP
- position: Before listing, confirm we hold the rights to trademarks, images and product photos; when a complaint comes in, forward it to the Legal Point Person the same day.
- fallback: —
- walk_away: Using other people's product images or brand names to drive traffic.
- why: An infringement complaint leads straight to delisting, and repeated complaints lead to suspension.
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### MKT-LAW-01 · Governing law and jurisdiction
- dimension: LAW
- position: Taiwanese platforms usually provide for the laws of the Republic of China (Taiwan) and Taiwan courts.
- fallback: Where a foreign platform's terms are governed by foreign law, handle it under the click-to-accept exception in R4: the Legal Point Person leaves a X1 record.
- walk_away: Foreign law and foreign arbitration, and the platform accounts for more than half of revenue. → R4
- why: In a dispute, where you have to sue and how much it costs decide whether the terms are of any use to you.
- law: EC-45
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —
