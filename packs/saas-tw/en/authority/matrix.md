---
translation_of: zh-TW
file: authority/matrix
language: en
applies_to_bu: all
currency: TWD
state: template
thresholds:
  sell: { X: "[FILL: suggested starting point 500,000]", Y: "[FILL: suggested starting point 3,000,000]" }
  buy:  { X: "[FILL: suggested starting point 200,000]", Y: "[FILL: suggested starting point 1,000,000]" }
last_reviewed: "[FILL: date]"
---

# Approval Authority Matrix

> This file explains. The thresholds and approvers that take effect are in `authority.toml`; where the two differ, `authority.toml` wins.

**This matrix answers one question only: who gets to decide.** It does not answer whether a clause is good or bad — that is the job of the playbook and risk tiering.

## How to read it

- First find the `decision_type` for the contract type, then find the approver by which band the amount falls into.
- **Between amount and risk, take whichever is stricter.** A NT$50,000 contract that touches any item in `reserved.md` skips the amount bands and goes straight to the reserved matters row.
- `legal_role`: `none` = no Legal Point Person needed; `review` = the Legal Point Person must look at it and leave comments, but cannot veto; `consent` = it cannot be signed if the Legal Point Person (or outside counsel) does not agree.
- In a company without a dedicated lawyer, the "Legal Point Person" is the person designated to own the contract process (often the COO or CFO). For `consent`-level items, the Legal Point Person should consult outside counsel.
- `confidence` for each row: `template` (this pack's default) → `reconstructed` (worked back from records of contracts actually signed) → `instructed` (expressly authorised by the board or the CEO).

## How to count the amount

| Contract | Basis for the amount |
|---|---|
| Seller (customer contracts) | **Total contract value (TCV)**: all fees over the committed term, including one-time onboarding fees; auto-renewals are not counted in the first term, but renewal terms are looked at separately |
| Buyer (purchasing) | **Total committed for the first term**; where there is a minimum purchase, count the minimum commitment; if it auto-renews and you cannot exit before the end of the first term, count two terms |
| Contracts with no payment (NDAs, cooperation MOUs, free trials) | An amount of zero **does not mean zero risk**; always check the reserved matters separately |
| Framework contracts (MSAs, master agreements) | Count the **estimated total of orders over the next year**, not the first order |

`[FILL]` the X and Y thresholds (in NT$, or equivalent in your currency). The suggested starting points are for companies of 20–80 people with annual revenue from several tens of millions of NT$ up to NT$200 million. **Calibrate them against the actual signatories and amounts of your last twenty signed contracts**; see question two of `setup`.

## Main table

Fill in roles by job title, not names (names go in `room.toml`, and only on express instruction).

| decision_type | Description | ≤ X | X – Y | > Y | legal_role | confidence |
|---|---|---|---|---|---|---|
| `sell.subscription.standard` | Our subscription terms, **not one word changed** | Head of Sales | Head of Sales + Finance | CEO | none | template |
| `sell.subscription.negotiated` | Our terms, but with changes | Head of Sales + Legal Point Person | CEO + Legal Point Person | CEO + Legal Point Person | review | template |
| `sell.customer_paper` | The customer's contract or purchasing terms | Head of Sales + Legal Point Person | CEO + Legal Point Person | CEO + Legal Point Person (outside counsel recommended) | consent | template |
| `sell.pilot` | Trial, POC, proof of concept | Head of Sales | CEO | CEO | review | template |
| `sell.custom_dev` | Includes custom development, implementation project, SOW | Head of Sales + Head of Engineering | CEO + Head of Engineering | CEO + Head of Engineering + Legal Point Person | review | template |
| `sell.dpa` | Personal data processing terms requested by a customer | Data Protection Lead | Data Protection Lead + Legal Point Person | Same as left | review | template |
| `buy.saas` | Buying SaaS tools, software licences | Department Head | Department Head + Finance | CEO + Finance | none (≤Y) / review (>Y) | template |
| `buy.cloud_infra` | Cloud infrastructure, data centres, CDN | Head of Engineering | Head of Engineering + Finance | CEO + Head of Engineering + Finance | review | template |
| `buy.contractor` | Outsourced development, freelancers, consultants | Department Head | Department Head + Finance | CEO | review | template |
| `nda.mutual_our_paper` | Our NDA template, not one word changed | Any manager | — | — | none | template |
| `nda.other` | The other side's NDA, or our NDA with changes | Legal Point Person | — | — | review | template |
| `marketing.publicity` | Using a customer's trademark, case study, press release | Head of Marketing | — | — | none | template |
| `amend.or.renew` | Amendment, renewal, early termination, notice of non-renewal | As per original contract type | As per original contract type | As per original contract type | As per original contract type | template |
| `legal.respond` | Answering security questionnaires, vendor due diligence questionnaires, data subject requests | Data Protection Lead / Head of Engineering | — | — | review | template |
| `advice.engage_external` | Engaging outside counsel or accountant opinions | Legal Point Person ≤ [FILL: NT$50,000] | CEO | CEO | — | template |

## Risk acceptance (risk.accept)

Read these rows **together with the amount table, and take the higher of the two**. The risk tier (X0–X3) is set by `review` based on "impact"; **likelihood never lowers the tier**.

| decision_type | Tier | Who may accept | Required record |
|---|---|---|---|
| `risk.accept.X0` | Low, standard terms | The approver for that contract | None |
| `risk.accept.X1` | Medium-high, capped | Head of Sales (or Department Head) + Legal Point Person | Five elements of an acceptance record |
| `risk.accept.X2` | Severe, or uncapped | CEO + Legal Point Person, outside counsel opinion recommended | Five elements of an acceptance record |
| `risk.accept.X3` | Involves regulators, licences, or could threaten the company's survival | CEO + board (or all directors) + outside counsel | Five elements of an acceptance record + board minutes |

The five elements of an acceptance record: one sentence stating the exposure clearly · tier · why it is accepted (written in business language) · what could reduce it · who accepted it, and the date. **Writing only "approved" is not a record.**

## Reserved matters (regardless of amount)

| decision_type | Trigger | Who decides | legal_role |
|---|---|---|---|
| `reserved.R1`–`reserved.R6`, `reserved.S1`–`reserved.S2` | See `reserved.md` | CEO | consent |

## No-lawyer mode

This pack assumes by default that the company **has no lawyer**. Wherever the review steps would otherwise call for a lawyer (setting positions at G2, sending externally at G4, releasing for signature at G5, accepting X0 risk, `legal_role`), in this pack the Legal Point Person takes that on, subject to the three rules below.

### 1. Who the Legal Point Person is

[FILL: job title; COO or CFO recommended. The CEO should not double up, because the CEO is often the approver, and reviewing a deal you approve yourself is no review at all]

**Every record must state:** `reviewed_by_role: Legal Point Person (not legally qualified)`. Do not write "reviewed by legal". This field exists so that, once there really is a lawyer, you know which decisions need to be looked at again.

### 2. When outside counsel is required

Not when something "looks serious", but when any one of these structural conditions is met:

| # | Condition | Reason |
|---|---|---|
| E1 | Any of R1, R2, R4 or R5 in `reserved.md` is triggered, and the other side does not accept our fallback position | These four are hard to undo if you get them wrong: uncapped liability, transfer of IP and data, foreign law and foreign courts, regulators |
| E2 | Risk tier X2 or above, and any question in the boundedness test cannot be answered | If you don't know where the cap is, you don't know what you are accepting |
| E3 | The governing law or jurisdiction is not Taiwan | All of this pack's Taiwan-law basis stops applying |
| E4 | You receive a certified demand letter (存證信函), a lawyer's letter, or papers from a court or regulator | There are statutory deadlines, and the reply itself is a position |
| E5 | The contract has to go to a board or shareholders' meeting resolution (for example, transfer of the whole or a main part of the business or assets, Company Act (公司法) art. 185) | |
| E6 | Investment, loan, equity or M&A documents | Not covered by this pack |

> **Jurisdiction swap:** Company Act art. 185 (shareholder special resolution for sale of the whole or main business) has as its analogue the shareholder approval required for a "sale of substantially all assets" (e.g., Delaware DGCL §271) or the local equivalent.

**Keys in `escalation.toml`:** E1 `reserved_fallback_rejected`; E2 `exposure_unbounded`; E3 `foreign_governing_law` (the R4 click-through carve-out applies here too: a buy within `carve_out_max_value` on a large vendor's non-negotiable online terms does not fire it); E4 `litigation_or_threat` and `regulator_or_authority_contact`; E5 `shareholder_or_board_resolution`; E6 `financing_or_ma_document`.

Outside counsel budget: the `advice.engage_external` row. **Approve the annual budget in advance**, so that escalation does not get stuck on who pays. [FILL: annual budget ______; usual law firm ______]

### 3. How far the system may go in no-lawyer mode

| May say | May not say |
|---|---|
| "This clause differs from your playbook position, and here is how" | "This one is fine to sign" |
| "This clause triggers reserved matter R1; under the authority matrix the CEO decides" | "This risk is small, it's fine to accept" |
| "Under Civil Code (民法) art. 222, an exclusion like this is usually void, because…" | "A court will definitely rule this way" |
| "This clause meets E1; we recommend outside counsel" | Treat a `template` or `proposed` position as one the company has already decided |

**A `template` or `proposed` playbook row can never on its own make a contract GREEN.** At G2 it can only offer "a suggested place to start negotiating".

## Two questions you will definitely be asked

**"Who approves contracts the CEO signs personally?"** The authority matrix binds "the company", not just employees. When the CEO signs a reserved matter, an acceptance record should still be kept and reported at the next board meeting. Anything beyond the authority given by the Company Act or the articles of incorporation (for example, transfer of the whole or a main part of the business or assets, Company Act art. 185) needs a shareholders' meeting.

**"What if the written authority differs from who actually signs?"** That is the most valuable finding from building this matrix. **Do not quietly change one side**: list the gaps and let the CEO decide whether to change the matrix or change the practice.
