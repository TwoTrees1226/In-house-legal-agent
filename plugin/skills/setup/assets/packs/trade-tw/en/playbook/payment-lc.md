---
translation_of: zh-TW
file: playbook/payment-lc
contract_type: Payment terms, letters of credit, open-account credit and remittances
posture: both
decision_type: credit.open_account / finance.lc
pack: trade-tw@0.1.0
language: en
---

# Playbook: Payment, Letters of Credit and Open-Account Credit

A trading company's margin is usually only a few percent, and a single uncollectable payment can wipe out a whole year's profit. This playbook is not about "whose terms"; it is about **when the money moves, through whom, and into which account**.

**Every row is `state: template`.**

---

### PAY-TERM-01 · The ladder of payment methods
- dimension: PAY
- position: Based on the customer's credit and track record, choose the highest level below that applies:
  1. Full payment in advance (T/T in advance)
  2. Deposit of [FILL: 30]% + balance before shipment or against a copy of the bill of lading
  3. Sight letter of credit (L/C) (issued or confirmed by a bank acceptable to us)
  4. Documents against payment (D/P)
  5. Open-account credit (O/A) within an approved credit limit, with export credit insurance or security
  6. Open-account credit without insurance → `credit.open_account`
- fallback: A new customer's first order is at least level 2; consider level 5 only after [FILL: 12] months of dealings with no overdue payments.
- walk_away: Open-account credit straight away for a new customer, with no insurance and no security. → S2
- mirror: IMP-PAY-01 · LOG-RELEASE-01
- why: The payment method decides what leverage we still have when "the goods have gone and the money hasn't come". D/P leaves the bank holding the documents; open-account credit leaves us with nothing.
- law: TW-25
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### PAY-CREDIT-01 · Credit limit
- dimension: PAY
- position: Each customer's credit limit is approved by Finance under `credit.open_account` in `authority.toml` and recorded in the customer master file; the limit covers **goods shipped but unpaid plus orders accepted but not yet shipped**; any order that would take a customer over its limit is held at the sales side.
- fallback: Take out export credit insurance (for example, export credit insurance from the Export-Import Bank of the Republic of China (Taiwan EXIM)), with the credit limit capped at the limit the insurer approves.
- walk_away: Shipping without an approved credit limit.
- mirror: —
- why: No single amount is large, but added together they are the total loss when a customer defaults. The credit limit is a company-level decision, not a sales decision.
- law: TW-25 · TW-131
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### PAY-LC-01 · Receiving a letter of credit (we are the beneficiary)
- dimension: PAY
- position: Check it clause by clause on the day it arrives: the issuing bank is acceptable, UCP 600 applies, the place of expiry is Taiwan, the latest shipment date and expiry date are achievable, and we can **obtain the documents ourselves**; if there is a "soft clause", require an amendment before shipping.
- fallback: Where the issuing bank is high-risk, ask a Taiwan bank to add its confirmation.
- walk_away: The letter of credit has a soft clause (for example, requiring an inspection certificate signed by the buyer or its representative, or becoming effective only on separate notice from the buyer), and we ship without an amendment.
- mirror: —
- why: A letter of credit looks only at documents, not at goods. If a single word in the documents doesn't comply, the bank can refuse to pay; a soft clause lets the buyer decide whether we get paid, and then it isn't really a letter of credit.
- law: TW-130
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### PAY-LC-02 · Opening a letter of credit (we are the applicant)
- dimension: PAY
- position: The documents required must prove we have really received the goods we want: a third-party inspection certificate (AQL per OEM-AQL-01), a certificate of origin, a full set of original bills of lading, and an insurance policy (unless we insure); the latest shipment date matches our delivery dates downstream.
- fallback: —
- walk_away: —
- mirror: OEM-AQL-01 · EXP-INCO-01
- why: The bank must pay against complying documents, whatever the actual state of the goods. The only thing we can control is which documents we require when the credit is opened.
- law: TW-130
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### PAY-BANK-01 · Change of payee bank account
- dimension: PAY
- position: The contract states the supplier's receiving account; **any notice changing the receiving account must be confirmed by calling the supplier's known contact on the phone number already in the contract (not the number in the new email)**, and after confirmation the Finance Manager approves before payment. Send buyers the same reminder: we never change our receiving account by email.
- fallback: —
- walk_away: Changing the account and paying on the strength of just one email, LINE or WeChat message. → S2
- mirror: —
- why: "The supplier says it has changed banks" is the most common fraud on trading companies. Once money is wired to a fraudster's account it is almost impossible to recover, and under the contract we usually still have to pay again.
- law: TW-25
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### PAY-DEP-01 · Prepayments and deposits (when we pay)
- dimension: PAY
- position: Prepayments or deposits do not exceed [FILL: 30]% of the order value; above that, require the supplier to provide a bank advance payment guarantee or switch to a letter of credit.
- fallback: For a new supplier, pay in instalments, paying the next instalment only after the pre-shipment inspection is passed.
- walk_away: A new supplier asks for 100% prepayment with no guarantee at all.
- mirror: IMP-PAY-01
- why: A prepayment is an unsecured loan from us to the supplier.
- law: TW-25
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### PAY-CUR-01 · Currency and exchange rates
- dimension: PRICE
- position: Buy and sell in the same currency; where the currencies differ, Finance decides whether to hedge; quotes are valid for no more than [FILL: 30] days.
- fallback: If the exchange rate moves by more than ±[FILL: 3]% from the agreed rate, the parties renegotiate the price.
- walk_away: —
- mirror: EXP-PRICE-01 · IMP-PRICE-01
- why: Buying in US dollars and selling in NT dollars, three months of exchange-rate movement can exceed the gross margin.
- law: —
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### PAY-LATE-01 · Default interest and suspension of shipments
- dimension: PAY
- position: Late payments bear default interest at [FILL: %] per year; if any payment is more than [FILL: 15] days overdue, we may suspend shipments on other orders.
- fallback: Agree only the right to suspend shipments.
- walk_away: —
- mirror: —
- why: Where no rate is agreed, the statutory rate under Taiwan law is 5% per year (Civil Code (民法) §203); only an agreed rate can be higher, but any part of an agreed rate above 16% per year is void (Civil Code §205, as amended in 2021). The right to suspend shipments must be written into the contract first; otherwise we may ourselves be in breach.
- law: TW-26
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### PAY-LIM-01 · Limitation period
- dimension: PAY
- position: The receivables system sends a reminder for every receivable within [FILL: 18] months after it falls due; for anything [FILL: 90] days overdue, decide whether to use an outside collection agency or start arbitration or litigation.
- fallback: —
- walk_away: —
- mirror: —
- why: Under Taiwan law, claims for the price of goods supplied by merchants, manufacturers and handicraftsmen have a short two-year limitation period (Civil Code §127 ⑧). Limitation periods abroad differ, but most are not long either.
- law: TW-25
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

---

*Drafted by AI. Not legal advice.*
