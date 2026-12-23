---
translation_of: zh-TW
file: authority/matrix
pack: ecommerce-tw@0.1.0
language: en
applies_to_bu: all
currency: TWD
state: template
thresholds:
  sell: { X: "[FILL: suggested starting point 300,000]", Y: "[FILL: suggested starting point 1,500,000]" }
  buy:  { X: "[FILL: suggested starting point 100,000]", Y: "[FILL: suggested starting point 500,000]" }
last_reviewed: "[FILL: date]"
written_by: Claude (AI)
---

# Approval Authority Matrix (E-commerce)

> This file explains. The thresholds and approvers that take effect are in `authority.toml`; where the two differ, `authority.toml` wins.

**This matrix answers one question only: who gets to decide.** Whether a clause is good or bad is left to the playbook and risk tiering.

## The biggest difference between e-commerce and other industries

A software company's risk mostly sits in "one big contract"; an e-commerce company's risk mostly sits in "one small decision multiplied thousands of times". Changing one sentence of the returns rules, cancelling a batch of orders with a pricing error, launching an auto-renewing membership: the amount looks like zero every time, yet it lands on every consumer at once, and the regulator can impose a fine directly (Consumer Protection Act (消費者保護法) art. 56-1; see EC-09 in `jurisdictions/TW.md`).

So this matrix has two kinds of rows:

1. **Rows banded by amount** (logistics, suppliers, influencers, corporate sales, software): find the approver by amount.
2. **Rows decided by event** (changing terms, promotion rules, product claims, cancelling orders, subscriptions and gift vouchers, joining a platform, payment): there is a single approver whatever the amount. These rows have no amount threshold, on purpose.

## How to read it

- First find the `decision_type` for the contract or event; for rows with amount bands, then see which band the amount falls into.
- **Between amount and risk, take whichever is stricter.** A NT$50,000 influencer contract that touches any item in `reserved.md` skips the amount bands and goes to the reserved matters instead.
- `legal_role`: `none` = no Legal Point Person needed; `review` = the Legal Point Person must look at it and leave comments, but cannot veto; `consent` = it cannot go ahead if the Legal Point Person does not agree.
- In a company without a dedicated lawyer, the "Legal Point Person" is the person designated to own the contract process (often the COO or CFO). For `consent`-level matters, the Legal Point Person should consider whether to consult outside counsel.

## How to count the amount

| Contract | Basis for the amount |
|---|---|
| Purchasing stock, contract manufacturing | **Total purchases committed for the first term**; where there is a minimum order quantity, count the minimum quantity times the unit price; include any tooling or development fees |
| Logistics, warehousing, 3PL | **Estimated service fees for one year**, not one month; where there is a guaranteed minimum volume or minimum amount, count the minimum |
| Influencers, sponsored posts | Cash fee + market value of free products + estimated commission; **all work with the same influencer within one year is added together**, to stop deals being split |
| Software subscriptions | Total committed for the first term; if it auto-renews and you cannot exit before the end of the first term, count two terms |
| Corporate sales, group buys, distribution (selling side) | Total contract price; for framework contracts, the estimated total of orders over the next year |
| Documents with no payment (NDAs, cooperation MOUs, platform terms) | An amount of zero **does not mean zero risk**; always check the reserved matters separately |

`[FILL]` the X and Y thresholds. The suggested starting points are for brand e-commerce companies of 5 to 50 people with annual revenue from several tens of millions of NT$ up to NT$300 million. **Calibrate them against your last twenty actually signed contracts and the people who actually signed them**; see question two of `setup`.

## Main table

Fill in roles by job title, not names (names go in `room.toml`, and only on express instruction).

| decision_type | Description | ≤ X | X – Y | > Y | legal_role |
|---|---|---|---|---|---|
| `consumer.terms_change` | Change the terms of sale, returns and exchanges policy, privacy notice or membership terms | Head of E-commerce + Legal Point Person | — | — | consent |
| `consumer.campaign` | Rules for promotions, coupons, spend-and-get gifts, prize draws | Head of Marketing | — | — | review |
| `consumer.claims_copy` | Product pages and ad copy for regulated categories | Head of Marketing + Legal Point Person | — | — | consent |
| `consumer.order_cancel` | Cancel consumer orders already formed (pricing error, stock-out) | CEO + Legal Point Person | — | — | consent |
| `consumer.prepaid_or_subscription` | Subscriptions, auto-renewing memberships, gift vouchers, stored value, cash-redeemable points, long pre-orders | CEO + Legal Point Person | — | — | consent |
| `consumer.complaint` | Consumer disputes, platform complaints, letters from a consumer ombudsman | Head of Customer Service | — | — | review |
| `platform.join` | Join or keep using an e-commerce marketplace | CEO | — | — | review |
| `buy.payment` | Payment, third-party payment, card acquiring, buy now pay later | Head of Finance + CEO | — | — | review |
| `buy.logistics` | Logistics, home delivery, convenience-store pickup, warehousing, 3PL | Head of Operations | Head of Operations + Head of Finance | CEO + Head of Finance | review |
| `buy.supplier` | Purchasing stock, OEM/ODM, consignment | Head of Purchasing | Head of Purchasing + Head of Finance | CEO + Head of Finance | review |
| `buy.kol` | Influencers, sponsored posts, live-stream selling | Head of Marketing | Head of Marketing + Head of Finance | CEO | review |
| `buy.saas` | Shop builder platforms, marketing tools, customer service systems | Department Head | Department Head + Head of Finance | CEO + Head of Finance | none (≤Y) / review (>Y) |
| `marketing.affiliate_program` | Affiliate marketing, referral commission, group-buy leader commission programmes | Head of Marketing + Legal Point Person | — | — | consent |
| `sell.b2b` | Corporate sales, bulk group buys, distribution, wholesale | Head of Sales | Head of Sales + Head of Finance | CEO | review |
| `nda.mutual_our_paper` | The company's NDA template, not one word changed | Any Manager | — | — | none |
| `nda.other` | The other side's NDA, or our template with changes | Legal Point Person | — | — | review |
| `legal.respond` | Data subject requests, platform infringement reports, routine enquiries from authorities | Data Protection Lead or Head of E-commerce | — | — | review |
| `advice.engage_external` | Engage outside counsel or an accountant | Legal Point Person ≤ [FILL: suggested 30,000] | CEO | — | none |

Amendments, renewals, early termination and notices of non-renewal use the original contract's decision_type.

### Why it is split this way

- **Changing terms needs `consent`; promotion rules only need `review`.** Once the terms change, that is the contract content of every order; promotion rules are mostly one-off campaigns, and a mistake can be fixed in the next one. But if promotion copy makes efficacy claims or hides conditions, it falls under S2 and goes back to the reserved matters.
- **Cancelling orders needs the CEO.** Point 5 of the Mandatory and Prohibited Provisions for Standard-Form Online Retail Contracts (零售業等網路交易定型化契約應記載及不得記載事項) requires that "once the contract is formed, it shall be duly performed", and the regulator's position is that a business may not simply refuse to perform on the grounds of a pricing error (EC-07, EC-14). Cancelling a batch of orders is a legal, customer-complaint and reputation decision all at once.
- **Joining a platform is decided by the CEO, whatever the amount.** Platform contracts are usually click-through and cannot be changed, and the amount field is zero, but a major platform often makes up more than half of revenue; a suspension or withheld payouts hit the whole company's cash flow.
- **Payment is decided by two people together.** The payment contract decides when money comes in, how much can be held back as a reserve, and who bears chargebacks — in effect, it decides the company's working capital.

## Risk acceptance (risk.accept)

Read together with the amount table, **and take the higher of the two**. The risk tier (X0–X3) is set by `review` based on "impact"; **likelihood never lowers the tier**.

| Tier | Situation | Who may accept | Required record |
|---|---|---|---|
| X0 | Low, standard terms | The contract's approver | None |
| X1 | Medium-high, capped | Department Head + Legal Point Person | Five elements of an acceptance record |
| X2 | Severe, or uncapped | CEO + Legal Point Person, outside counsel opinion recommended | Five elements of an acceptance record |
| X3 | Involves regulators or licences, or could threaten the company's survival | CEO + Board (or all directors) + Outside Counsel | Five elements + board minutes |

The five elements of an acceptance record: one sentence stating the exposure clearly · tier · why it is accepted (in business language) · what could reduce it · who accepted it, and the date. **Writing only "approved" is not a record.**

## Reserved matters (regardless of amount)

| decision_type | Trigger | Who decides | legal_role |
|---|---|---|---|
| `reserved.R1`–`reserved.R6`, `reserved.S1`–`reserved.S2` | See `reserved.md` | CEO + Legal Point Person | consent |

## No-lawyer mode

This pack assumes by default that the company **has no lawyer**. What would otherwise be a lawyer's job (setting positions at G2, sending externally at G4, releasing for signature at G5, accepting X0 risk, `legal_role`) is taken on by the Legal Point Person, subject to the three rules below.

### 1. Who the Legal Point Person is

[FILL: job title; COO or CFO recommended. The CEO should not double up, because the CEO is often the approver, and reviewing a case you approve yourself is no review at all.]

**Every record must state:** `reviewed_by_role: Legal Point Person (not legally qualified)`. Do not write "reviewed by legal". This field lets the company know, once it has a lawyer, which decisions need to be looked at again.

### 2. When outside counsel is required

Not when something "looks serious", but when any one of these structural conditions is met:

| # | Condition | Reason |
|---|---|---|
| E1 | Any of R1, R2, R4 or R5 is triggered, and the other side does not accept our fallback position | These four are hard to undo if you get them wrong: uncapped liability, transfer of brand and data, foreign law and foreign courts, regulators |
| E2 | Risk tier X2 or above, and nobody can say where the cap is | If you don't know where the cap is, you don't know what you are accepting |
| E3 | The governing law or jurisdiction is not Taiwan (except the click-through platform carve-out in R4) | All of this pack's Taiwan-law basis stops applying |
| E4 | You receive a certified demand letter (存證信函), a lawyer's letter, or papers from a court or a regulator (including a consumer ombudsman, a city or county consumer protection office, the Ministry of Digital Affairs (數位發展部, MODA), the Fair Trade Commission (公平會, FTC) or a local health department) | There are statutory deadlines, and the reply itself is a position |
| E5 | A board or shareholders' meeting resolution is required | |
| E6 | Investment, loan, equity or M&A documents | Not covered by this pack |
| E7 | A product safety incident, a possible takedown or recall, or someone injured | Product liability under Consumer Protection Act art. 7 onward is strict (no-fault) liability, and the first public statement will be quoted (EC-13) |
| E8 | A letter from a consumer group, a surge of complaints about the same problem in a short time, or someone threatening a collective claim | The Consumer Protection Act provides for group actions, so single small claims can turn into a collective case |

**Keys in `escalation.toml`:** E1 `reserved_fallback_rejected`; E2 `exposure_unbounded`; E3 `foreign_governing_law` (the R4 click-through platform carve-out applies here too); E4 `litigation_or_threat` and `regulator_or_authority_contact`; E5 `shareholder_or_board_resolution`; E6 `financing_or_ma_document`; E7 `product_safety_or_recall`; E8 `consumer_group_action`. E7 and E8 are this pack's two additions.

Outside counsel budget: the `advice.engage_external` row. **Approve the annual budget in advance**, so that escalation does not get stuck on who pays. [FILL: annual budget ______; usual law firm ______]

### 3. What the system may say in no-lawyer mode

| May say | May not say |
|---|---|
| "This clause differs from the playbook position, and here is how" | "This one is fine to sign" |
| "This triggers reserved matter S1; under the authority matrix the CEO decides" | "This risk is small, it's fine to accept" |
| "Under the online retail mandatory and prohibited provisions, an agreement like this is usually void, because…" | "A court will definitely rule this way" |
| "This meets E7; we recommend outside counsel" | Treat a `template` or `proposed` position as one the company has already decided |

**A `template` or `proposed` playbook row can never on its own make a contract GREEN.** At G2 it can only offer "a suggested place to start negotiating".

## Two questions you will definitely be asked

**"Who approves terms the boss changes personally in the back office?"** The authority matrix binds the company, not just employees. When the CEO changes the terms, an acceptance record should still be kept, and the Legal Point Person told. Back-office permissions (who can change the terms page, who can change the returns rules, who can cancel orders) are the real enforcement point; see `bu/all.md`.

**"What if the written authority differs from what actually happens?"** That is the most valuable finding from building this matrix. **Do not quietly change one side**: list the gaps and let the CEO decide whether to change the matrix or change the practice.
