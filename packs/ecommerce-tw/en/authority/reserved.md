---
translation_of: zh-TW
file: authority/reserved
pack: ecommerce-tw@0.1.0
language: en
calibrated_for: ecommerce-tw
state: template
rule: If any item is triggered, ignore the amount and use the reserved matters row in the authority matrix (CEO decides, Legal Point Person consent)
written_by: Claude (AI)
---

# Reserved Matters (E-commerce)

> This file explains. The switches and numbers that take effect are in `reserved.toml`; where the two differ, `reserved.toml` wins.

**No matter how small the amount, if any of the items below applies, escalate it.** A zero-value "site-wide change to the returns rules" can be more dangerous than the biggest stock purchase of the quarter.

## Calibration rules

The `setup` principle: **calibrate, don't rewrite.** Do only three things: delete what truly doesn't apply · fill in the numbers in square brackets · add one or two items at most. Adding ten items will not make you safer. It will only turn everything RED, and within a quarter everyone will be working around this document.

This pack has already added two e-commerce-specific items (S1, S2). **Please do not add any more.**

---

## R1 · Liability that goes beyond the company itself

- Uncapped liability for damages or indemnity, or a cap hollowed out by carve-outs (see the boundedness test in `review`). The most common sources in e-commerce: a platform or supplier requiring us to "compensate all losses", or a logistics contract pushing all the risk of lost goods back onto us.
- The company guaranteeing someone else's debt, providing security or endorsements, above [FILL: NT$ ____]
  - Company Act (公司法) art. 16(1): unless other laws or the articles of incorporation allow it to give guarantees, a company **may not act as a guarantor at all**; if it does, the responsible person is personally liable on the guarantee (EC-44). [FILL: whether the articles of incorporation allow guarantees]
- A **reserve or delayed payout** that a platform or payment provider can hold back, above [FILL: suggested ____%] of monthly revenue, or with no release deadline
- Liquidated damages that can add up to more than [FILL: suggested ____% of that contract's amount]
- Lending company funds to others in any form (Company Act art. 15)

> **Jurisdiction swap:** Company Act art. 16 has no general equivalent in the US or UK; check the company's articles, board authority and corporate benefit instead.

## R2 · Transferring or tying up brand and data

- Assigning the rights in our trademarks, packaging designs, product photos or videos, or granting an exclusive licence
- In a contract manufacturing agreement, the moulds, drawings, formulas or specifications belong to the manufacturer, or we cannot take them to another factory
- **Giving member or order personal data to a third party** for marketing (brand collaborations, influencer prize-draw lists, cross-industry alliances) without the data subject's consent or another lawful basis (Personal Data Protection Act (個人資料保護法, PDPA) art. 20, EC-20)
- Buying or swapping lists
- Transferring personal data to [FILL: regions the company has not assessed], or the other side requires the data to be stored only in a specific country
- Using consumer data to train models or providing it to an outside AI service, beyond the original purpose of collection

## R3 · Taking away the company's exits

- Exclusive listing on a single platform, exclusive supply, or a ban on selling through other channels
- **Lowest-price guarantees** (a platform requiring that you never sell cheaper on other channels than on it), or most-favoured terms
- A minimum purchase volume by us (as buyer) above [FILL: NT$ ____], or for longer than 12 months
- Auto-renewal for longer than [FILL: suggested 1 year] with no opportunity to give notice of non-renewal
- Non-compete or non-solicitation for longer than [FILL: 12] months
- Incorporating a document **that the other side can change on its own, without notice, and without giving us a right to exit**
- **Calibration for platform terms:** the seller terms of almost every major e-commerce marketplace can be changed unilaterally. If `platform_terms_carve_out = true`, joining a platform does not trigger R3 because of "unilateral changes"; instead, the Legal Point Person keeps one X1 acceptance record and names one person to check the platform's announcements once a quarter. Without this calibration every platform turns RED, and this list will be worked around within a month.

## R4 · Moving the governing law or the place of disputes

- The governing law is not the law of the Republic of China (Taiwan)
- The seat of arbitration or the court with jurisdiction is outside Taiwan, or is in a place where the other side **has no assets at all**
- Involves countries, entities or persons on export control or economic sanctions lists (watch for this when shipping cross-border)
- **Calibration for click-through terms:** when buying from a well-known international provider on standard, non-negotiable online terms (ad platforms, cross-border marketplaces, shop-building tools), with a first-term commitment ≤ [FILL: the buy-side X], foreign governing law **does not trigger R4**. Instead, the Legal Point Person keeps one X1 acceptance record, which carries over to later orders from the same provider.

## R5 · Regulated categories or a regulated counterparty

- We sell or endorse any of these categories: food with efficacy claims, cosmetics, health food, medical devices, infant food, alcohol, medicines, or any other goods that need a licence before they can be listed (EC-33 to EC-36)
  - **Whether these categories can be sold online, what may be said about them and who gets fined** are each governed by their own regulator; the Mandatory and Prohibited Provisions for Standard-Form Online Retail Contracts (零售業等網路交易定型化契約應記載及不得記載事項) do not deal with them.
  - Calibration: fill in `categories_sold` in `reserved.toml` with the categories the company actually sells. Any category not filled in is treated as regulated.
- The other side is a government agency, state-owned enterprise or school (subject to the Government Procurement Act (政府採購法)), or a bank, insurer, securities firm or electronic payment institution
- Any contract that requires a prior licence, registration or regulator consent before it can be performed

## R6 · No baseline to compare against

- An important dimension of the contract or event has **no `approved` row** in the playbook. `template` and `proposed` rows do not count.
- This will trigger often early in adoption — that means the system is working, not failing. Every decision written back to the playbook makes it trigger one time less.

---

## S1 (e-commerce-specific) · One decision, borne by thousands of consumers

- Changing the terms of sale, returns and exchanges rules, rules on who pays shipping, or the privacy notice
- Cancelling more than [FILL: suggested 10] orders already formed (pricing error, overselling, stock-out)
- Launching subscriptions, auto-renewing memberships, gift vouchers or electronic tickets, stored value, or cash-redeemable points
- Pre-order delivery periods longer than [FILL: suggested 30] days
- Why it is reserved: where consumer-facing standard-form terms breach the mandatory or prohibited provisions announced by the regulator, the term is void, and a mandatory provision forms part of the contract even if it was not written in (Consumer Protection Act (消費者保護法) art. 17, EC-06); failing to correct it within the time limit can be fined again for each failure (EC-09). The same mistake happens on every order at once, and it is usually decided the night before a big sales event.
- The regulator is considering a ban on "pre-set consent to auto-renewal charges" (EC-08), so subscription decisions in particular should be checked against the latest announcements.

## S2 (e-commerce-specific) · Marketing claims and endorsement

- Product pages, ads or influencer scripts that make efficacy claims such as medical effects, therapeutic effects, weight loss or skin whitening, or use before-and-after photos
- Comparative advertising (naming, or making identifiable, a competitor)
- Sponsored content that does not clearly disclose it is an ad, or an influencer describing a user experience that is not real
- Prize draws, free gifts or limited-time offers that do not clearly state the conditions, such as eligibility, quantity and time limit
- Referral commissions with two or more levels (sales of a downline are also shared with the upline), which may amount to multi-level marketing (EC-32)
- Why it is reserved: under Fair Trade Act (公平交易法) art. 21, an advertiser can be fined NT$50,000 to NT$25 million, and an influencer (endorser) who knew or could have known and still endorsed is jointly liable for damages with the advertiser (EC-30). Food and cosmetics claims carry their own penalties as well. Ad copy is usually written by one person in marketing and goes live straight away; this is the only point where it can be stopped.

---

## Deletion and adjustment log

| Date | Who | What was done | Why |
|---|---|---|---|
| [FILL] | [FILL] | e.g., removed alcohol from R5 | We don't sell alcohol |
