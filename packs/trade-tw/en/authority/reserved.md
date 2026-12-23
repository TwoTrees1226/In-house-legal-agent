---
translation_of: zh-TW
file: authority/reserved
pack: trade-tw@0.1.0
language: en
calibrated_for: trade-tw
state: template
rule: If any item is triggered, regardless of amount, go to the reserved matters row of the authority table (decided by the General Manager, with the consent of the Legal Point Person)
---

# Reserved Matters

> This file is an explanation. The switches and numbers in effect are in `reserved.toml`; where the two disagree, `reserved.toml` prevails.

**However small the amount, if it touches any of the items below, it escalates.** A USD 20,000 order whose end user is a military research institute is far more dangerous than a standard USD 3 million order.

## Calibration rules

The `setup` principle: **calibrate, don't rewrite.** Do only three things: delete what truly doesn't apply · add one or two items specific to your industry · fill in the numbers in square brackets.

This pack has already added two items specific to trading (S1, S2). **Please don't add more.** Ten reserved matters won't make you safer; they will only turn every document RED, and within a quarter everyone will be working around this document.

---

## R1 · Liability beyond the company itself

- Damages or indemnities with no cap; or a cap hollowed out by carve-outs
- **Indirect losses and lost profits not excluded.** The most typical case in trading: the buyer demands that we compensate it for production line stoppages, penalties it owes its own customers, and loss of goodwill. Under Civil Code (民法) §216, unless expressly excluded, lost profits fall within the scope of damages
- Liquidated damages for late delivery or quality that can add up to more than [FILL: suggested 10]% of the order amount
- The company guarantees, provides security for or endorses for others, or issues performance bonds or bank guarantees above [FILL: NT$ ____]
  - Company Act (公司法) §16 I: unless permitted by other laws or the articles of incorporation, a company **may not act as a guarantor**. [FILL: whether the articles of incorporation allow guarantees] (`jurisdictions/TW.md` TW-09)
- Uncapped indemnities for product liability or recall costs, without matching product liability insurance on our side

## R2 · Handing over intellectual property, brands, tooling and customer data

- A distributor or agent registers our or the principal's trademark locally in its own name
- Tooling we paid for or shared the cost of belongs to the supplier, or the supplier can use it to produce for others
- Our drawings, specifications or formulas are handed to a contract manufacturer without confidentiality and use restrictions
- Customer lists or end-buyer data are handed to a supplier or principal without a non-circumvention agreement (see `nda-noncircumvention.md`)
- The other side demands rights to designs or improvements we developed

## R3 · Taking away the company's way out

- We grant or accept exclusivity for more than [FILL: suggested 24] months, or without performance conditions
- Our minimum purchase commitment exceeds [FILL: NT$ ____], and falling short means paying the difference or losing the agency
- Automatic renewal for more than [FILL: suggested 1] year with no chance to opt out of renewal
- Non-compete or non-solicitation lasting more than [FILL: 12] months
- A distribution or agency agreement with **no right to terminate at will and no fixed term**. Note: Civil Code §561 provides that where a commercial agency has no fixed term, either party may terminate it at any time on three months' notice. If the other side's governing law is foreign, for example in EU member states, the agent may have a statutory claim for compensation on termination
- Reference to a document that **the other side can change on its own, without notice, and that we cannot exit** (for example "per Party A's latest supplier code of conduct")

## R4 · Disputes ending up where nothing can be enforced

In the SaaS pack, "governing law other than Taiwan law" triggers this item. In trading, that would turn every export order RED. So this pack looks instead at **whether it can be enforced**, not at **which country's law applies**:

- **Exclusive jurisdiction of a foreign court** is agreed, and the other side is the debtor (usually we sell and they owe the money)
- The other side has **no assets at all** in the seat of arbitration or the place of the court, and a judgment or arbitral award from that place would be hard to enforce in the other side's country
- The governing law is foreign, the **amount exceeds** [FILL: `carve_out_max_value`], and it is not in the company's pre-approved list of dispute resolution methods, `approved_forums`
  - Suggested pre-approved list ([FILL: company to confirm]): Chinese Arbitration Association, Taipei (CAA) (Taipei); Singapore International Arbitration Centre (Singapore); Hong Kong International Arbitration Centre (Hong Kong)
- The other side demands that our General Terms of Sale be excluded in favour of its own terms, and both the governing law and the dispute forum in its terms are in its country

> Why look at "enforcement": Taiwan is not a party to the New York Convention, so a foreign arbitral award must be recognised in Taiwan by application under Arbitration Act (仲裁法) §47 to §49; whether an award or judgment made in Taiwan can be enforced abroad depends on the other country. Where you can actually collect the money matters more than which country's law applies. See TW-21 to TW-121 in `jurisdictions/TW.md`.

## R5 · The other side is the government or a regulated party, or the goods need a permit

- Customers subject to the Government Procurement Act, such as government agencies, public schools and state-owned enterprises (they will use the PCC's "Procurement of Goods model contract"; see `sources.md`)
- Goods that need a permit, registration or inspection to be imported or sold in Taiwan: food, drugs, medical devices, cosmetics, toxic chemical substances and chemical substances of concern, and commodities subject to mandatory inspection announced by the Bureau of Standards, Metrology and Inspection (BSMI)
- Any contract that cannot be performed without prior filing, a permit or the consent of a competent authority
- The other side is a financial institution such as a bank or insurer (its outsourcing rules will require terms such as audit rights)

## R6 · No baseline to compare against

- An important dimension of the contract has **no `approved` row** in the playbook. `template` and `proposed` don't count.
- This will trigger often in the early days of adoption, which shows the system is working. Each decision written back means one fewer trigger.

---

## S1 (trade-specific) · Export control, sanctions and end use

Escalates if any item is triggered, **and at the same time meets outside counsel condition E3**:

- A screening hit: the counterparty, end user, consignee, notify party or paying bank appears on any of the lists to be checked (see `policies/screening-checklist.md`)
- The goods may be Strategic High-Tech Commodities (dual-use, common military, or on the sensitive or high-tech commodities lists for specific countries)
- The destination or transshipment point is a controlled or sanctioned area
- Any red flag appears: the other side won't explain the end use; the order doesn't fit the other side's line of business; willingness to pay far above market price; a request to deliver to a freight forwarder or freight station as the final destination; payment in cash or from a third-country account
- A single order above [FILL: `end_use_statement_above`] without an End-Use Certificate
- The goods contain US-origin components or technology and are to be re-exported to a destination or party controlled by the US (the US Export Administration Regulations may have extraterritorial effect; this pack doesn't go into it, and such cases always escalate)

Why it is reserved: Foreign Trade Act (貿易法) §27 punishes the unauthorised export of Strategic High-Tech Commodities to controlled areas with imprisonment of up to five years; the Trade Administration can also suspend imports and exports or revoke the importer/exporter registration (Foreign Trade Act §27-1, §27-2). This is not a risk that can be allocated by contract terms.

## S2 (trade-specific) · Payment and credit exposure

- After shipment, the customer's outstanding receivable would exceed the limit approved under `credit.open_account`
- Handing over the original bill of lading, releasing the bill of lading (telex release), or switching to telex release before receiving payment or a reliable payment guarantee
- Accepting a letter of credit with "soft clauses": an inspection certificate that must be signed by the applicant, effectiveness only on separate notice from the applicant, and the like (see `payment-lc.md`)
- **Changes to the receiving or paying bank account**: any notice saying "we've changed banks" or "please remit to this account" must never be acted on until confirmed by a call-back through an existing contact method
- The payer or payee is not the contracting party, or is in a third country
- Prepayment to a new supplier above [FILL: NT$ ____] without a performance bond or letter of credit

Why it is reserved: a trading company's biggest single loss is usually not the terms but the money. With business email compromise that changes the bank account, a single email can make a whole shipment's payment vanish, and it is almost never recovered.

---

## Deletion and adjustment log

| Date | Who | What was done | Why |
|---|---|---|---|
| [fill in] | [fill in] | Example: switched off medical devices under R5 | We don't import medical devices |

---

*Drafted by AI. Not legal advice.*
