---
translation_of: zh-TW
file: authority/matrix
pack: manufacturing-tw@0.1.0
language: en
applies_to_bu: all
currency: TWD
state: template
thresholds:
  sell: { X: "[FILL: suggested starting point 1,000,000]", Y: "[FILL: suggested starting point 10,000,000]" }
  buy:  { X: "[FILL: suggested starting point 300,000]", Y: "[FILL: suggested starting point 3,000,000]" }
last_reviewed: "[FILL: date]"
written_by: Claude (AI)
---

# Approval Authority Matrix

> This file explains. The thresholds and approvers that take effect are in `authority.toml`; where the two differ, `authority.toml` wins.

**This matrix answers one question only: who gets to decide.** Whether a clause is good or bad is the job of the playbook and risk tiering.

## How to read it

- First find the `decision_type` for the contract type, then find the approver by which band the amount falls into.
- **Between amount and risk, take whichever is stricter.** A NT$100,000 order that touches any item in `reserved.md` skips the amount bands and goes straight to the reserved matters row.
- `legal_role`: `none` = no Legal Point Person needed; `review` = the Legal Point Person must look at it and leave comments, but cannot veto; `consent` = it cannot be signed if the Legal Point Person (or outside counsel) does not agree.
- In a factory without a dedicated lawyer, the "Legal Point Person" is the person designated to own the contract process, usually the head of finance, the head of administration or a special assistant.
- `confidence` for each row: `template` (this pack's default) → `reconstructed` (worked back from contracts actually signed) → `instructed` (expressly authorised by the Board or the General Manager).

## Why the thresholds are higher than for software

Manufacturing contracts are naturally larger in amount, but margins are thin. A NT$3 million order may carry only NT$300,000 of gross profit; liquidated damages of just 10% wipe out the whole order. So the thresholds in this pack **look at "whether this order would eat the profit if it goes wrong"**, not at the size of revenue.

The suggested starting points are for small and medium-sized manufacturers with 30 to 200 employees and annual revenue of several hundred million NT$. **Calibrate them against the actual approvers and amounts on your last twenty signed contracts and purchase orders** (question two of `setup`).

## How to count the amount

| Contract | Basis for the amount |
|---|---|
| A single customer purchase order | The total amount of that purchase order |
| Framework supply agreements, annual contracts, OEM / ODM agreements | **The estimated total of orders over the next twelve months**, not the first purchase order; where the customer gives forecast volumes, use the forecast |
| Raw material and component purchasing | The total committed for the first term; where there is a minimum purchase, count the minimum commitment; if it auto-renews and you cannot exit before the end of the first term, count two terms |
| Outsourced processing | The estimated total processing fees over the next twelve months, **plus the value of the materials we hand over** (the materials are in their hands, and so is the risk) |
| Equipment purchase | The total price including installation, trial runs, training and spare parts |
| Contracts with no payment (NDAs, sampling, tooling held on consignment) | An amount of zero **does not mean zero risk**; always check the reserved matters separately; for tooling held on consignment, use the replacement cost of the tooling |

**No splitting orders.** Splitting one deal into several small orders to get around authority limits counts as exceeding authority; purchase orders to the same supplier, for the same item, within thirty days are added together.

## Main table

Fill in roles by job title, not names (names go in `room.toml`, and only on express instruction).

| decision_type | Description | ≤ X | X – Y | > Y | legal_role | confidence |
|---|---|---|---|---|---|---|
| `sell.po.our_terms` | Customer accepts **our quotation and terms of sale** by purchase order, with no added conditions | Head of Sales | Head of Sales + Head of Production Control | General Manager | none | template |
| `sell.customer_terms` | Terms on the back of the customer's purchase order, general purchasing conditions, supplier agreements, framework supply agreements | Head of Sales + Legal Point Person | General Manager + Legal Point Person | General Manager + Legal Point Person (outside counsel recommended) | consent | template |
| `sell.oem_odm` | OEM / ODM contract manufacturing agreements | General Manager + Legal Point Person | Same as left | Same as left | consent | template |
| `sell.quality_agreement` | Quality agreements, warranty, sharing of recall and batch defect costs, supplier manuals | Head of Quality Assurance + Legal Point Person | General Manager + Head of Quality Assurance | General Manager + Head of Quality Assurance + Legal Point Person | review | template |
| `sell.sample_dev` | Sampling, trial production, development fees, loan of samples | Head of Sales + Head of R&D | General Manager | General Manager | review | template |
| `buy.materials.po` | Buying raw materials and components on **our purchase order** | Head of Purchasing | Head of Purchasing + Finance | General Manager + Finance | none | template |
| `buy.materials.framework` | Annual contracts, long-term contracts, minimum purchase volumes, or using the supplier's terms | Head of Purchasing + Legal Point Person | General Manager + Head of Purchasing | General Manager + Finance + Legal Point Person | review | template |
| `buy.outsourced_processing` | Outsourced processing, outsourced production steps | Head of Production Control + Head of Quality Assurance | General Manager + Head of Production Control | General Manager + Finance + Legal Point Person | review | template |
| `buy.equipment` | Purchase and installation of equipment, tooling, production lines | Plant Manager | Plant Manager + Finance | General Manager + Finance + Legal Point Person | review | template |
| `buy.onsite_work` | Contracted work on our premises, such as equipment repair and maintenance or construction in the plant | Plant Manager + Safety Officer | Plant Manager + Finance + Safety Officer | General Manager + Safety Officer | review | template |
| `buy.waste` | Entrusted removal, treatment and reuse of industrial waste | Plant Manager + Environmental Officer | n/a | n/a | review | template |
| `tooling.custody` | Ownership, custody and return of moulds, dies and jigs | Head of Production Control + Legal Point Person | n/a | n/a | review | template |
| `nda.mutual_our_paper` | Our NDA template, not one word changed | Any manager | n/a | n/a | none | template |
| `nda.other` | The other side's NDA, or our template with changes | Legal Point Person | n/a | n/a | review | template |
| `amend.or.renew` | Amendment, renewal, early termination, order cancellation, notice of non-renewal | As per original contract type | As per original contract type | As per original contract type | As per original contract type | template |
| `legal.respond` | Customer audits, supplier questionnaires, compliance declarations | Head of Quality Assurance or Head of EHS | n/a | n/a | review | template |
| `advice.engage_external` | Engaging outside counsel, accountants or professional engineers | Legal Point Person ≤ [FILL: NT$50,000] | General Manager | General Manager | n/a | template |

**Confirming a delivery date is also a decision.** When sales replies to a customer "Yes, we can deliver on [date]", they are accepting the risk of liquidated damages. So before a delivery date goes out, the Head of Production Control must first confirm the three numbers in `policies/delay-cascade.md`. This step does not need the Legal Point Person, but it cannot be skipped.

## Risk acceptance (risk.accept)

**Read these rows together with the amount table, and take the higher of the two.** The risk tier (X0–X3) is set by `review` based on impact; **likelihood never lowers the tier**.

| decision_type | Tier | Who may accept | Required record |
|---|---|---|---|
| `risk.accept.X0` | Low, standard terms | The approver for that contract | None |
| `risk.accept.X1` | Medium-high, capped | Head of Sales or Head of Purchasing + Legal Point Person | Five elements of an acceptance record |
| `risk.accept.X2` | Severe, or uncapped | General Manager + Legal Point Person, outside counsel opinion recommended | Five elements of an acceptance record |
| `risk.accept.X3` | Involves personal injury or regulators, or could threaten the company's survival | General Manager + Board (or all directors) + outside counsel | Five elements of an acceptance record + Board minutes |

The five elements of an acceptance record: one sentence stating the exposure clearly · tier · why it is accepted (written in business language) · what could reduce it · who accepted it, and the date. **Writing only "approved" is not a record.**

## Reserved matters (regardless of amount)

| decision_type | Trigger | Who decides | legal_role |
|---|---|---|---|
| `reserved.R1`–`reserved.R6`, `reserved.S1`–`reserved.S2` | See `reserved.md` | General Manager | consent |

## No-lawyer mode

This pack assumes by default that the company **has no lawyer**. Wherever the review process would otherwise call for a lawyer (setting positions at G2, sending externally at G4, releasing for signature at G5, accepting X0 risk, `legal_role`), in this pack the Legal Point Person takes that on, subject to the three rules below.

### 1. Who the Legal Point Person is

[FILL: job title; the head of finance or the head of administration is recommended. The General Manager should not double up, because the General Manager is often the approver, and reviewing a deal you approve yourself is no review at all]

**Every record must state:** `reviewed_by_role: Legal Point Person (not legally qualified)`. Do not write "reviewed by legal". This field exists so that, once there really is a lawyer, you know which decisions need to be looked at again.

### 2. When outside counsel is required

Not when something "looks serious", but when any one of these structural conditions is met:

| # | Condition | Reason | Matching key in `escalation.toml` |
|---|---|---|---|
| E1 | R1, R2, R4, R5 or S1 is triggered, and the other side does not accept our fallback position | These are hard to undo if you get them wrong: uncapped liability, technology leaking out, foreign courts, regulators, a whole order eaten up by liquidated damages | `reserved_fallback_rejected` |
| E2 | Risk tier X2 or above, and any question in the boundedness test cannot be answered | If you don't know where the cap is, you don't know what you are accepting | `exposure_unbounded` |
| E3 | The governing law or jurisdiction is not Taiwan | All of this pack's Taiwan-law basis stops applying | `foreign_governing_law` |
| E4 | You receive a certified demand letter (存證信函), a lawyer's letter, or papers from a court or regulator | There are statutory deadlines, and the reply itself is a position | `litigation_or_threat`, `regulator_or_authority_contact` |
| E5 | A product causes personal injury or property damage, or a customer or regulator demands a recall | Product liability may be joint and may not depend on fault, and civil, criminal and administrative cases can run at the same time | `product_injury_or_recall` |
| E6 | A workplace accident happens in the plant, or there is pollution or illegal dumping of waste | The principal business may be jointly liable with the contractor; evidence must be preserved at once | `workplace_or_environmental_incident` |
| E7 | Goods, technology or customers may fall under export controls or on a sanctions list | Breaches carry criminal liability and cannot be fixed afterwards | `export_control_hit` |
| E8 | A contract that needs a Board or shareholders' meeting resolution (for example, transfer of the whole or a main part of the business or assets, Company Act art. 185) | | `shareholder_or_board_resolution` |
| E9 | Investment, loan, equity or M&A documents | Not covered by this pack | `financing_or_ma_document` |

> **Jurisdiction swap:** Company Act art. 185 (shareholder special resolution for sale of the whole or main business) has as its analogue the shareholder approval required for a "sale of substantially all assets" (e.g., Delaware DGCL §271) or the local equivalent.

Outside counsel budget: the `advice.engage_external` row. **Approve the annual budget in advance**, so that escalation does not get stuck on who pays. [FILL: annual budget ______; usual law firm ______]

### 3. How far the system may go when there is no lawyer

| May say | May not say |
|---|---|
| "This clause differs from your playbook position, and here is how" | "This one is fine to sign" |
| "This clause triggers S1; under the authority matrix the General Manager decides" | "This risk is small, it's fine to accept" |
| "Under Civil Code art. 252, a court can reduce excessive liquidated damages, but only if you go to court" | "A court will definitely rule this way" |
| "This clause meets E5; we recommend outside counsel" | Treat a `template` or `proposed` position as one the company has already decided |

**A `template` or `proposed` playbook row can never on its own make a contract GREEN.**

## Two questions you will definitely be asked

**"Who approves contracts the owner signs personally?"** The authority matrix binds "the company", not just employees. When the owner signs a reserved matter, an acceptance record should still be kept and reported at the next Board meeting. Anything beyond the authority given by the Company Act or the articles of incorporation, such as transferring a main part of the business or assets (Company Act art. 185), needs a shareholders' meeting.

**"What if the written authority differs from who actually stamps the seal?"** That is the most valuable finding from building this matrix. **Do not quietly change one side**: list the gaps and let the General Manager decide whether to change the matrix or change the practice. In small and medium-sized factories, the most common gap is "purchase orders stamped with the purchasing department's own seal", so check this in particular.

---

*Drafted by AI. Not legal advice.*
