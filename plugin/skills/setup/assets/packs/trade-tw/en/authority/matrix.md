---
translation_of: zh-TW
file: authority/matrix
pack: trade-tw@0.1.0
language: en
applies_to_bu: all
currency: TWD
state: template
thresholds:
  sell:   { X: "[FILL: suggested starting point 2,000,000]", Y: "[FILL: suggested starting point 10,000,000]" }
  buy:    { X: "[FILL: suggested starting point 1,000,000]", Y: "[FILL: suggested starting point 5,000,000]" }
  credit: { X: "[FILL: suggested starting point 500,000]", Y: "[FILL: suggested starting point 3,000,000]" }
  claims: { X: "[FILL: suggested starting point 100,000]", Y: "[FILL: suggested starting point 1,000,000]" }
last_reviewed: "[FILL: date]"
---

# Authority Matrix

> This file is an explanation. The thresholds and approvers in effect are in `authority.toml`; where the two disagree, `authority.toml` prevails.

**This table answers only one question: who can decide.** Whether the terms are good is left to the playbooks and risk tiering.

## How to read it

- First find the contract type's `decision_type`, then see which band the amount falls in to find the approver.
- **Between amount and risk, take whichever is stricter.** An order of fifty thousand dollars that touches any item in `reserved.md` skips the amount bands and goes straight to reserved matters.
- `legal_role`: `none` means the Legal Point Person is not needed; `review` means the Legal Point Person must look at it and leave comments but cannot veto; `consent` means it cannot be signed without the agreement of the Legal Point Person (or outside counsel).
- In a company without a dedicated lawyer, the "Legal Point Person" is the person designated to run the contract process, usually the Finance Manager or the operations manager.

## How amounts are counted

The easiest mistake for a trading company is to treat "one order" as "one contract".

| Document | Basis for the amount |
|---|---|
| Single sale (PI, sales confirmation, buyer's PO) | The **total amount** of that order, including freight and insurance (if we pay them) |
| Framework agreement, annual supply agreement | The **estimated total of orders over the next year**, not the first order |
| Distribution or agency agreement | Where we appoint someone else: the other side's **estimated first-year purchases**. Where we obtain agency rights: our **first-year minimum purchase commitment**; if there is no minimum commitment, use the estimated first-year purchases |
| Credit limit (`credit`) | The customer's **highest outstanding receivable at any one time**, including goods shipped but not yet due and goods invoiced but not yet shipped |
| Claim settlement (`claims`) | The **total we give up**: refunds, discounts, replacement costs, freight and inspection fees we bear |
| Foreign currency | Converted at the Bank of Taiwan spot selling rate on the day the request is submitted; [FILL: or the company's usual exchange rate] |
| Documents with no amount (NDAs, letters of intent) | An amount of zero **does not mean zero risk**; always check the reserved matters separately |

The suggested starting points suit trading companies of 10–80 people with annual revenue from tens of millions to a few hundred million NT dollars. **Please calibrate them against the amounts and approvers of your last twenty actual deals**; see question two of `setup`.

## Main table

Fill in job titles for roles, not names.

| decision_type | Description | ≤ X | X – Y | > Y | legal_role | confidence |
|---|---|---|---|---|---|---|
| `sell.export.our_terms` | Our PI / sales confirmation + our General Terms of Sale, **not a word changed** | Sales Manager | Sales Manager + Finance Manager | General Manager | none | template |
| `sell.export.negotiated` | The buyer's PO terms or a framework agreement, or our terms modified | Sales Manager + Legal Point Person | General Manager + Legal Point Person | General Manager + Legal Point Person | consent | template |
| `sell.domestic` | Sales to domestic business customers | Sales Manager | Sales Manager + Finance Manager | General Manager | none / review / review | template |
| `sell.channel.appoint` | Appointing overseas distributors, agents, commission agents | General Manager + Legal Point Person | Same | Same | consent | template |
| `buy.purchase.our_terms` | Our PO + our general purchasing terms, not a word changed | Purchasing Manager | Purchasing Manager + Finance Manager | General Manager | none | template |
| `buy.purchase.negotiated` | The supplier's terms of sale, or our terms modified | Purchasing Manager + Legal Point Person | General Manager + Legal Point Person | General Manager + Legal Point Person | review | template |
| `buy.oem_quality` | OEM / ODM, quality agreements, tooling | Purchasing Manager + Quality Assurance Manager | General Manager + Quality Assurance Manager | General Manager + Quality Assurance Manager + Legal Point Person | review | template |
| `buy.channel.take` | Obtaining distribution or agency rights in Taiwan for a foreign brand | General Manager + Legal Point Person | Same | Same | consent | template |
| `buy.logistics` | Freight forwarding, customs brokerage, warehousing, cargo insurance | Shipping Manager | Shipping Manager + Finance Manager | General Manager | none / none / review | template |
| `credit.open_account` | Granting customers credit limits (O/A, D/A, D/P) | Sales Manager + Finance Manager | Finance Manager + General Manager | General Manager | none | template |
| `finance.lc` | Confirming L/C terms, amendments, accepting discrepancies | Finance Manager | — | — | review | template |
| `claims.settle` | Concessions or settlements on quality, shortage or delay claims | Sales Manager | Sales Manager + General Manager | General Manager + Legal Point Person | none / review / consent | template |
| `compliance.screening` | Export control and sanctions screening determinations | Export Screening Officer | — | — | review | template |
| `nda.mutual_our_paper` | Our confidentiality and non-circumvention template, not a word changed | Any manager | — | — | none | template |
| `nda.other` | The other side's NDA, or our template modified | Legal Point Person | — | — | review | template |
| `advice.engage_external` | Engaging outside counsel, surveyors or inspection bodies | Legal Point Person ≤ [FILL: 50,000] | General Manager | General Manager | — | template |
| Amendment, renewal, termination | Per the original contract type | Per the original contract | Per the original contract | Per the original contract | Per the original contract | template |

### Three design choices specific to trading companies, and why

1. **Credit limits get their own row.** For a trading company, "accepting 60 days open account" is far more dangerous than "accepting the other side's governing law". Having the Sales Manager approve the sales contract while Finance co-approves the credit separates "the person who wants the deal" from "the person who bears the loss if the money isn't collected".
2. **The Sales Manager cannot approve the buyer's terms alone.** The terms on the back of a buyer's PO almost always lengthen the warranty, add indirect losses and add late-delivery penalties. You only know whether you can carry these terms by comparing them with our purchase contract (back-to-back), so this is `consent`.
3. **Export screening is determined by one person only, and a hit always escalates.** Screening is not a negotiation; there is no "sales thinks it's fine". Anything determined to be a hit or to carry a red flag always goes to reserved matter S1 and meets outside counsel condition E3.

## Risk acceptance (risk.accept)

Read **together with the amount table, and take the higher**. The risk tier (X0–X3) is set by `review` based on "impact"; **likelihood never lowers the tier**.

| Tier | Meaning | Who can accept | Record required |
|---|---|---|---|
| X0 | Low, standard terms | The approver for that contract | None |
| X1 | Medium-high, capped | Sales or Purchasing Manager + Legal Point Person | Five-element acceptance record |
| X2 | Serious or uncapped | General Manager + Legal Point Person; outside counsel's opinion recommended | Five-element acceptance record |
| X3 | Involves regulators, criminal liability or the company's survival | General Manager + board of directors + outside counsel | Five-element acceptance record + board minutes |

The five elements of an acceptance record: the exposure in one clear sentence · the tier · why it is accepted (in business terms) · what can reduce it · who accepted it, and the date. **Writing only "agreed" is not a record.**

## Reserved matters (regardless of amount)

| decision_type | Trigger | Who decides | legal_role |
|---|---|---|---|
| `reserved.R1`–`reserved.R6`, `reserved.S1`–`reserved.S2` | See `reserved.md` | General Manager | consent |

## No-lawyer mode

This pack assumes by default that the company **has no lawyer**. What a lawyer would otherwise do in the review process is taken on by the Legal Point Person, subject to the three limits below.

### 1. Who the Legal Point Person is

[FILL: job title; Finance Manager or operations manager suggested. The General Manager should not double as this, because the General Manager is often the approver, and reviewing a matter you approve yourself is not a review.]

**Every record must state:** `reviewed_by_role: Legal Point Person (not legally qualified)`. Don't write "reviewed by legal". This field exists so that, if the company ever does have a lawyer, it knows which decisions to revisit.

### 2. When outside counsel must be brought in

Not when it "feels serious", but when any of the following structural conditions is met:

| # | Condition | Key in escalation.toml | Reason |
|---|---|---|---|
| E1 | R1, R2, R4 or R5 is triggered, and the other side won't accept our fallback position | `reserved_fallback_rejected` | Mistakes on these four are hard to undo |
| E2 | Risk tier X2 or above, and no one can say where the cap is | `exposure_unbounded` | If you don't know the cap, you don't know what you have accepted |
| E3 | An export screening hit, an unresolved red flag, or goods that may be Strategic High-Tech Commodities | `sanctions_or_export_control_hit` | Criminal liability (Foreign Trade Act (貿易法) §27), which cannot be resolved by negotiation |
| E4 | Receipt of a certified letter (存證信函), lawyer's letter, notice of arbitration, or court or regulator documents; a customs or Trade Administration investigation | `litigation_or_threat`, `regulator_or_authority_contact` | There are statutory deadlines, and the reply itself is a position |
| E5 | A product causes personal injury or needs a recall, or there is an allegation of intellectual property infringement | `product_safety_incident_or_recall`, `litigation_or_threat` | The importer is deemed the manufacturer (Consumer Protection Act (消費者保護法) §9), and recalls are a statutory obligation (Consumer Protection Act §10) |
| E6 | Exclusive jurisdiction of a foreign court is agreed | `foreign_court_exclusive` | Defending or claiming in a foreign court often costs more than the amount in dispute |
| E7 | A board or shareholders' resolution is needed, or it is an investment, loan, equity or M&A document | `shareholder_or_board_resolution`, `financing_or_ma_document` | Outside the scope of this pack |

**Why `foreign_governing_law` defaults to `false`:** in the SaaS pack, foreign governing law triggers outside counsel; in trading, overseas buyers asking for their own law is an everyday matter. What is really dangerous is not "foreign law" but "litigating in a foreign court" and "a judgment or arbitral award that can't be enforced", so these are handled by R4 and E6 instead. If you do almost only domestic deals, you can switch it back to `true`.

Budget for outside counsel: the `advice.engage_external` row. **Approve the annual budget in advance**, so escalation doesn't get stuck on who pays. [FILL: annual budget ______; usual law firm ______]

### 3. How far the system can go without a lawyer

| It can say | It cannot say |
|---|---|
| "This clause differs from your playbook position, and here is the difference" | "This one can be signed" |
| "The buyer wants a two-year warranty, the supplier only gives us one year, and no one is responsible for the year in between" | "This risk is small; it's fine to accept it" |
| "Under Maritime Act (海商法) §70, the carrier's liability is capped at about 666.67 units of Special Drawing Rights per package; any value of the goods above that has to be covered by insurance" | "The court will definitely rule this way" |
| "This matter meets E3; we recommend bringing in outside counsel" | Treating a `template` or `proposed` position as something the company has already decided |

## Two questions you will certainly be asked

**"Who approves an order the General Manager took personally?"** The authority table binds "the company". When the General Manager signs off on a reserved matter, an acceptance record is still required, and it should be reported at the next board meeting.

**"Sales has already said yes to the buyer on LINE or WeChat. What now?"** First confirm what was agreed. A contract does not need to be in writing to be formed (Civil Code (民法) §153), so an "OK" in a message may already have formed a contract or changed its terms. Don't pretend it didn't happen: attach screenshots of the messages to the contract request form, and let the approver decide whether to regularise it, ratify it, or correct it with the other side.
