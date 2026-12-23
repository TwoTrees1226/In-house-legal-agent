---
translation_of: zh-TW
file: playbook/consumer-terms-sell
contract_type: Online shopping terms (to consumers)
posture: sell
decision_type: consumer.terms_change / consumer.order_cancel / consumer.prepaid_or_subscription
pack: ecommerce-tw@0.1.0
language: en
public_model: Mandatory and Prohibited Provisions for Standard-Form Online Retail Contracts (零售業等網路交易定型化契約應記載及不得記載事項) (EC-07); Rules on Reasonable Exceptions to the Cancellation Right in Distance Sales (通訊交易解除權合理例外情事適用準則) (EC-04); Mandatory and Prohibited Provisions for Standard-Form Retail Goods (Services) Gift Voucher Contracts (零售業等商品（服務）禮券定型化契約應記載及不得記載事項) (EC-15)
written_by: Claude (AI)
---

# Playbook: Online shopping terms (to consumers)

This is not a negotiating draft. It is **the terms posted on the website, which apply to every consumer**. Their floor is set by agency announcements:

- **Mandatory provisions** become part of the contract automatically, even if they are not written in;
- **Prohibited provisions** are void even if they are written in;
- If the business does not correct them within the deadline, the competent authority may impose a fine for each violation (Consumer Protection Act (消費者保護法) art. 17 and art. 56-1; EC-06, EC-09).

So in this playbook, `fallback` means "how much more than the law we are willing to give consumers", which is a business decision; `walk_away` means "wording that would be void or get us fined".

**Every row is `state: template`.**

## Announcement cross-reference table

The agency announcement "Mandatory and Prohibited Provisions for Standard-Form Online Retail Contracts (零售業等網路交易定型化契約應記載及不得記載事項)" (announced by the Ministry of Economic Affairs (經濟部, MOEA) on 21 June 2010, in force 1 January 2011; point 5 amended 15 July 2016, in force 1 October of that year; administered by the Ministry of Digital Affairs (數位發展部, MODA) since 27 August 2022) has 14 mandatory provisions and 8 prohibited provisions. The table below is a summary, not the original text; check it against the original before going live (EC-07).

| Announcement item | Summary | Row in this file |
|---|---|---|
| Mandatory 1 | Business name, representative, phone, email, business address | CON-ID-01 |
| Mandatory 2 | Where a term is unclear, it is interpreted in the consumer's favour | CON-ID-01 |
| Mandatory 3 | Product name, price, specifications and other information on the web page form part of the contract | CON-ADV-01 |
| Mandatory 4 | Both parties agree to use electronic documents as declarations of intent | CON-ID-01 |
| Mandatory 5 | Provide a confirmation mechanism before the contract is formed; perform properly once it is formed | CON-FORM-01, CON-PRICE-01 |
| Mandatory 6 | A per-purchase quantity limit may be set for specific products | CON-FORM-01 |
| Mandatory 7 | Offer a choice of delivery place and method | CON-DEL-01 |
| Mandatory 8 | Explain payment methods; anything involving small consumer credit and the like must be disclosed proactively | CON-PAY-01 |
| Mandatory 9 | State shipping fees and who bears them; if not stated, the business bears them | CON-FEE-01 |
| Mandatory 10 | Returns and cancellation follow Consumer Protection Act art. 19 | CON-RET-01, CON-EXC-01 |
| Mandatory 11 | Protect personal data as the law requires | See `privacy-notice.md` |
| Mandatory 12 | On learning that an account has been used by someone else, immediately suspend transactions and use | CON-ACC-01 |
| Mandatory 13 | Keep the transaction system reasonably secure | CON-ACC-01 |
| Mandatory 14 | How consumer disputes are handled and the contact channel | CON-DSP-01 |
| Prohibited 1, 2 | Waiving or limiting personal data rights; using personal data beyond the purpose of the contract | See `privacy-notice.md` |
| Prohibited 3 | The business may unilaterally change product specifications, origin, accessories or the terms | CON-CHG-01 |
| Prohibited 4 | The business may cancel or terminate the contract at will and is excused in advance | CON-PRICE-01 |
| Prohibited 5 | The consumer waives or limits statutory rights to cancel or terminate | CON-RET-01 |
| Prohibited 6 | Advertising is "for reference only" | CON-ADV-01 |
| Prohibited 7 | The business's electronic transaction records are the sole evidence | CON-DSP-01 |
| Prohibited 8 | Excluding jurisdiction under Consumer Protection Act art. 47 or small-claims jurisdiction under Code of Civil Procedure (民事訴訟法) art. 436-9 | CON-LAW-01 |

---

### CON-ID-01 · Identity disclosure, interpretation principle and electronic documents
- dimension: COMP
- position: The opening paragraph of the terms states the company's full name, representative, customer service phone, email and business address; states "Where a term is unclear, it is interpreted in the consumer's favour"; and states that both parties agree to use electronic documents as declarations of intent.
- fallback: —
- walk_away: Only a contact form, with no phone number or address; or "the Company reserves the right of final interpretation".
- why: All three are mandatory provisions and count even if not written in. A "right of final interpretation" directly contradicts interpretation in the consumer's favour; writing it only makes us look unprofessional.
- law: EC-07 · EC-06
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-FORM-01 · Order confirmation mechanism and purchase limits
- dimension: COMP
- position: The last checkout step shows the products, quantities, unit prices, shipping fee, total and payment method, and the order is only submitted after the consumer presses confirm; an order notice is sent after submission. For best-selling or limited products, the per-order purchase limit is stated on the product page.
- fallback: —
- walk_away: No confirmation page, with one-click ordering that charges straight away; or telling the consumer about a quantity limit only after they order and cutting the order unilaterally.
- why: The confirmation mechanism is mandatory provision point 5; a purchase limit only works if it is disclosed before the order (mandatory 6).
- law: EC-07
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-PRICE-01 · Pricing errors and cancelling orders already formed
- dimension: REF
- position: Do not write "the Company reserves the right to accept or decline orders" or "an order is formed only once confirmed" into the terms as a basis for cancelling at will. When there is a pricing error, judge each case: whether the price error is so obvious that an ordinary person could tell, whether anyone placed orders in bulk, whether we were at fault; then the CEO and the Legal Point Person decide (`consumer.order_cancel`).
- fallback: If we decide not to ship, notify customers proactively, refund in full, offer compensation (a discount coupon or a price-difference offer), and keep a record of the assessment.
- walk_away: Cancelling all orders across the board under the terms without assessing each case; or not refunding, or delaying refunds, after cancelling. → S1
- why: The agency's position is that mandatory provision point 5 requires proper performance once the contract is formed, and a business may not refuse to perform at will on the ground of a pricing error; whether that amounts to abuse of rights or a breach of good faith is decided by the court case by case (EC-14). "Reserving a right to cancel" wording may also fall under prohibited provision point 4.
- law: EC-07 · EC-14
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-DEL-01 · Delivery method and shipping time
- dimension: SLA
- position: List the delivery options available (home delivery, convenience-store pickup, in-store pickup) and the estimated days to ship for each; for pre-order products, state the expected ship date on both the product page and the checkout page.
- fallback: If a pre-order is delayed, notify proactively and let the consumer choose to wait or to cancel with a full refund.
- walk_away: A pre-order period longer than [FILL: 30] days without S1 approval; or no right to cancel when there is a delay.
- why: Delivery method is mandatory provision point 7. A long pre-order period amounts to using consumers' money as working capital, and once delays pile up they turn into a collective complaint.
- law: EC-07
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-FEE-01 · Shipping fees
- dimension: PAY
- position: State the shipping fee amount, the free-shipping threshold and who bears it; return shipping is borne by us.
- fallback: —
- walk_away: Charging consumers a shipping fee that was not stated; or making consumers pay return shipping when they exercise the seven-day cancellation right.
- why: Shipping fees that are not stated are borne by the business (mandatory 9); the seven-day cancellation right is exercised "without bearing any cost" (Consumer Protection Act art. 19).
- law: EC-07 · EC-02
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-RET-01 · Seven-day cancellation right
- dimension: REF
- position: Within 7 days of receiving the goods, the consumer may return them or give written notice to cancel the contract, without giving a reason and without bearing any cost. We collect the goods within 15 days of receiving the written notice, and refund to the original payment method within 15 days of receiving the goods. Opening the packaging or trying the goods on, to the extent needed to inspect them, does not affect the return.
- fallback: Extend the review period to [FILL: e.g. 14] days, as a marketing selling point.
- walk_away: "No returns once opened", "No returns on sale items", "Returns subject to a handling fee", "Exchange only, no refunds", "Returns accepted only with complete original packaging" as general rules.
- why: Consumer Protection Act art. 19 is mandatory law; terms that restrict it are void and also breach prohibited provision point 5. The "7 days" is a cooling-off period, not a trial period, but inspection the consumer needs in order to check the goods does not extinguish the cancellation right (EC-05).
- law: EC-02 · EC-03 · EC-05 · EC-07
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-EXC-01 · Goods not covered by the seven-day cancellation right
- dimension: REF
- position: Claim an exception only for the seven categories listed in the "Rules on Reasonable Exceptions to the Cancellation Right in Distance Sales (通訊交易解除權合理例外情事適用準則)", and state it clearly on the product page **before the consumer orders**. The three categories e-commerce uses most: perishable goods or goods with a short shelf life, goods customised at the consumer's request, and personal hygiene products that have been opened.
- fallback: —
- walk_away: Declaring a whole product category or a whole campaign excluded; or writing it only deep in the terms page with no notice on the product page.
- why: An exception under article 2 of the Rules excludes the cancellation right only if "the business has informed the consumer"; without notice, or outside the seven categories, the goods can still be returned.
- law: EC-04
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-CHG-01 · Unilateral changes
- dimension: CHG
- position: Do not change the specifications, origin or accessories of goods in an order already formed; changes to the terms apply only to new orders placed after the change, and are announced on the website.
- fallback: Where a substitute is needed because an item is out of stock, get the consumer's consent first; if they do not consent, refund in full.
- walk_away: "The Company may change the product content or these terms at any time, and the consumer may not object."
- why: Prohibited provision point 3.
- law: EC-07
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-ADV-01 · Product page and advertising content
- dimension: COMP
- position: The name, price, specifications and images on the product page are treated as part of the contract; any difference between the product images and the actual item (colour, size) is explained in text.
- fallback: —
- walk_away: "Images for reference only" or "the actual item prevails" as disclaimer wording.
- why: Web page information is part of the contract (mandatory 3); advertising may not be described as for reference only (prohibited 6); and the business's obligations to consumers may not be lower than the content of its advertising (Consumer Protection Act art. 22).
- law: EC-07 · EC-10
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-PAY-01 · Payment methods and instalments
- dimension: PAY
- position: List the payment methods; where instalments or buy-now-pay-later are offered, state which provider offers them, the interest rate or fees, and the consequences of late payment.
- fallback: —
- walk_away: Naming us as the creditor of a buy-now-pay-later arrangement, or not disclosing interest and fees.
- why: Mandatory provision point 8 requires proactive disclosure of the parties to a credit transaction and its costs.
- law: EC-07
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-ACC-01 · Account security and unauthorised use
- dimension: COMP
- position: On learning that an account has been used by someone else, immediately suspend transactions and use; maintain reasonable system security measures.
- fallback: —
- walk_away: A blanket exclusion such as "Members bear their own losses if their account is stolen".
- why: Mandatory provision points 12 and 13.
- law: EC-07
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-SUB-01 · Subscriptions and auto-renewing memberships
- dimension: TERM
- position: Auto-renewal gets its own **separate tick box**, not ticked by default; before checkout, clearly show the renewal cycle, amount charged, charge date and how to cancel; notify before each charge; cancelling is as easy as signing up.
- fallback: Show the price that applies after the first-period discount ends at the time of signing up.
- walk_away: Auto-renewal agreed by default, or charges made without notice by default; cancelling requires a phone call or a paper letter. → S1
- why: The agency is amending the online transaction mandatory provisions and proposes to prohibit default consent to auto-renewal charges and to require a separate tick box and easy sign-up and exit (EC-08). Complying before the new rules take effect keeps the cost of changing the site lowest.
- law: EC-08 · EC-06
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-GIFT-01 · Gift vouchers, electronic tickets, stored value
- dimension: REF
- position: Before issuing, get approval from the CEO and the Legal Point Person (S1), and first confirm whether the "Mandatory and Prohibited Provisions for Standard-Form Retail Goods (Services) Gift Voucher Contracts (零售業等商品（服務）禮券定型化契約應記載及不得記載事項)" apply, along with their performance guarantee requirements (bank guarantee, trust, etc.).
- fallback: Issue only free, giveaway discount coupons (not gift vouchers), with the conditions of use and expiry stated.
- walk_away: Paid gift vouchers with no performance guarantee; or setting an expiry date on paid gift vouchers without confirming that the announcement allows it.
- why: Paid gift vouchers are money received in advance; if the company goes under, consumers have nowhere to claim, which is why the announcement requires a performance guarantee. If stored value can be transferred or withdrawn, it may also bring in electronic payment regulation (EC-15, EC-17).
- law: EC-15 · EC-17
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-PTS-01 · Membership points
- dimension: PRICE
- position: State how points are earned, the redemption ratio, the expiry period and how points are deducted on a return; announce changes to the points rules [FILL: 30] days in advance, and points earned before a change follow the original rules.
- fallback: —
- walk_away: "The Company may adjust or cancel points at any time without separate notice."
- why: There is no specific announcement on points, but the terms are still tested against Consumer Protection Act art. 12 ("terms that violate good faith and are grossly unfair are void") (EC-06); points that can be redeemed for cash additionally trigger S1.
- law: EC-06
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-DSP-01 · Complaints and dispute handling
- dimension: LAW
- position: State the customer service channels and handling times; handle consumer complaints appropriately within 15 days; keep order, conversation and logistics records, but do not make our records the sole evidence.
- fallback: —
- walk_away: "The Company's system records prevail in all cases."
- why: Mandatory provision point 14 and prohibited provision point 7; the Consumer Protection Act requires businesses to handle complaints appropriately within 15 days (EC-12).
- law: EC-07 · EC-12
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-LAW-01 · Governing law and jurisdiction
- dimension: LAW
- position: Laws of the Republic of China (Taiwan); the [FILL: company's location] District Court is the court of first instance, without excluding jurisdiction under Consumer Protection Act art. 47 (the court where the consumer relationship arose) or under the small-claims procedure.
- fallback: —
- walk_away: Agreeing only on the court where we are located while excluding other statutory jurisdiction; or choosing foreign law.
- why: Prohibited provision point 8.
- law: EC-07 · EC-11
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

---

## Five-minute self-check before going live

- [ ] The checkout page has a confirmation step showing the total and the shipping fee
- [ ] The terms contain none of "right of final interpretation", "for reference only", "no returns once opened", "no returns on sale items", "the Company's records prevail"
- [ ] Goods not covered by the seven-day cancellation right are flagged on the product page, and fall within the seven categories of the Rules
- [ ] Auto-renewal is a separate tick box and is not ticked by default
- [ ] Customer service phone, email and address are all there
