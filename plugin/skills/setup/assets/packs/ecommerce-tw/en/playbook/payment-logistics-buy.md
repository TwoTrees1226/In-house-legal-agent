---
translation_of: zh-TW
file: playbook/payment-logistics-buy
contract_type: Payment and logistics, warehousing, fulfilment
posture: buy
decision_type: buy.payment / buy.logistics
pack: ecommerce-tw@0.1.0
language: en
public_model: The Mandatory and Prohibited Provisions for Standard-Form Contracts for Third-Party Payment Services (第三方支付服務定型化契約應記載及不得記載事項) (EC-16) and the Mandatory and Prohibited Provisions for Standard-Form Contracts for Electronic Payment Institution Business (電子支付機構業務定型化契約應記載及不得記載事項) (EC-17) govern the provider's terms with consumer payers, not its terms with merchants, so they serve only as a reference; for logistics and warehousing, no merchant-facing model published by an authority was found
written_by: Claude (AI)
---

# Playbook: Payment, logistics, warehousing, fulfilment

These two kinds of contract decide **when the money comes in** and **where the goods go missing**. They are usually the provider's standard terms and a small company has limited room to negotiate, so the point is: understand them first, then decide whether to buy extra insurance or switch provider.

**Every row is `state: template`.**

## Payment (third-party payment, card acquiring, buy now pay later)

### PSP-SET-01 · Payout cycle and reserve
- dimension: PAY
- position: Payout cycle no longer than [FILL: suggested T+7]; rolling reserve no more than [FILL: suggested 5]%, released within [FILL: suggested 90] days.
- fallback: A higher reserve for a new merchant in the first quarter, reduced after three months according to the actual chargeback rate.
- walk_away: The reserve has no cap or no release period; the provider can extend payouts at will. → R1
- why: The reserve is frozen working capital, which is especially damaging before a major sales event.
- law: EC-40
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PSP-CB-01 · Chargebacks and fraudulent transactions
- dimension: REF
- position: We bear only losses from chargebacks on orders that were shipped and for which we can provide proof of shipment and delivery; the provider supplies 3-D Secure and fraud-control tools.
- fallback: Accept that we bear chargebacks, but the provider must notify us within [FILL: 7] days and give us the chance to submit evidence.
- walk_away: We bear all chargebacks, and the provider can set them off against any amount without notice.
- why: Losses from fraud and stolen cards usually end up with the merchant, and once the evidence deadline is missed there is nothing to be done.
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PSP-CARD-01 · Card numbers and payment data
- dimension: COMP
- position: Our systems do not store full card numbers or security codes; the payment provider handles them.
- fallback: —
- walk_away: Storing card numbers in our own database or a spreadsheet "to make refunds easier."
- why: If they leak, the liability and the notification duty are ours (`privacy-notice.md` PRV-SEC-01).
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PSP-TERM-01 · Termination and exit
- dimension: TERM
- position: Either party may terminate on [FILL: 30] days' notice; after termination, the reserve and unpaid amounts are settled within [FILL: 90] days.
- fallback: —
- walk_away: The provider can terminate immediately and withhold all funds for as long as it sees fit. → R1
- why: Switching payment providers is common, and the exit clause decides how much money is stuck when you switch.
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PSP-LIC-01 · Provider's credentials
- dimension: COMP
- position: Confirm the provider holds the appropriate credentials (an electronic payment institution licence, or registration as a third-party payment service provider as required), and that the funds it collects for us are protected by a trust or guarantee.
- fallback: —
- walk_away: Payments for goods collected by an individual or an unregistered business.
- why: If the funds collected on our behalf are not protected, then when the provider gets into trouble those are our receivables that we cannot recover (EC-16, EC-17).
- law: EC-16 · EC-17
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

## Logistics, home delivery, convenience-store pickup, warehousing, fulfilment (3PL)

### LOG-LOSS-01 · Loss of and damage to goods
- dimension: LIA
- position: The logistics provider is liable for loss, damage and delay in transit, with compensation based on the goods' actual value; where there is a per-item cap, it is not less than [FILL: NT$ ____].
- fallback: Accept a per-item compensation cap, but insure or declare value separately for high-value goods.
- walk_away: The logistics provider bears no liability for loss at all; or compensation is a multiple of the shipping fee and we cannot declare value.
- why: The Civil Code (民法) sets out a carrier's liability, but for valuables whose value was not declared the carrier may not be liable (EC-41); standard terms often push compensation very low.
- law: EC-41
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### LOG-COD-01 · Cash on delivery
- dimension: PAY
- position: Cash-on-delivery amounts are remitted within [FILL: suggested 7] days with a daily reconciliation statement; loss while the logistics provider holds the money is borne by the provider.
- fallback: —
- walk_away: No remittance deadline for collected amounts, or the logistics provider can deduct disputed fees from them. → R1
- why: Cash-on-delivery money sits with the logistics provider, which amounts to us lending it money.
- law: EC-41
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### LOG-WH-01 · Stock discrepancies and ownership of inventory
- dimension: LIA
- position: We own the inventory; discrepancies above [FILL: suggested 0.3]% are compensated by the warehouse at purchase cost; we may take stock at any time.
- fallback: Reconcile once a quarter, with no compensation for discrepancies within the tolerance.
- walk_away: The warehouse can hold all inventory over any dispute.
- why: If the warehouse claims a lien when the contract ends, inventory needed before peak season gets stuck.
- law: EC-41
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### LOG-SLA-01 · Dispatch times
- dimension: SLA
- position: Orders received before [FILL: 14:00] ship the same day; the provider bears re-shipping and return shipping costs for wrong or missing items.
- fallback: Separate dispatch times for major sales events.
- walk_away: No dispatch-time commitment at all, and no liability for wrong shipments.
- why: The shipping times we promise consumers (`consumer-terms-sell.md` CON-DEL-01) need a logistics contract to back them up.
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### LOG-DATA-01 · Recipient data
- dimension: COMP
- position: The logistics provider uses recipient data only for delivery and deletes it when the contract ends.
- fallback: —
- walk_away: The logistics provider can use recipient data to promote its own services. → R2
- why: The logistics provider is processing our personal data on our behalf (`privacy-notice.md` PRV-VEND-01).
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### LOG-TERM-01 · Termination and handover
- dimension: TERM
- position: On termination, the provider cooperates in moving the inventory to a location we designate within [FILL: 14] days, and keeps shipping as normal during the handover.
- fallback: —
- walk_away: Settlement only after termination, with no goods released until settlement.
- why: The worst thing about switching warehouses is neither side shipping.
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —
