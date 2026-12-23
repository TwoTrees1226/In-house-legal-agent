---
translation_of: zh-TW
file: playbook/README
pack: trade-tw@0.1.0
language: en
---

# Playbook: format and rules of use

A playbook records **the company's position**: for each type of contract and each risk dimension, what we ask for first, how far we will go at most, and what we will never accept.

## What each row looks like

```
### EXP-PAY-01 · Payment terms
- dimension: PAY
- position: What we ask for at the start
- fallback: How far we will go at most if the other side refuses
- walk_away: At this point we don't sign, or it is escalated as a reserved matter
- mirror: The matching row in the contract on the other side (back-to-back)
- why: Why (in words the sales team understands)
- law: Legal basis, pointing to a row in jurisdictions/TW.md
- state: template | proposed | observed | approved
- source: trade-tw@0.1.0
- approved_by: (job title, not a person's name)
- date:
```

`id` format: `<contract type>-<dimension code>-<number>`. Contract type codes: `EXP` export and domestic sales · `IMP` import and domestic purchasing · `OEM` contract manufacturing and quality · `DSA` appointing a distributor · `DTK` taking on an agency or distributorship · `LOG` logistics · `PAY` payment and letters of credit · `NDA` confidentiality and non-circumvention.

## The trade pack adds one field: mirror

`mirror` points to **the matching row in the contract on the other side**. For example, the mirror of `EXP-WAR-01` (the warranty we give the buyer) is `IMP-WAR-01` (the warranty the supplier gives us).

When reviewing a sales contract, look at the mirror first: **has the supplier promised us what we are promising the buyer?** If not, the gap is our own exposure and must be stated clearly in the acceptance record. This is the place trading companies most often overlook, and where they most often lose money.

## What the states mean (the most important section)

| State | Meaning | Can it support GREEN? |
|---|---|---|
| `template` | A starting point provided by this pack, with reasons; the company has not decided yet | **No**. In triage it is treated as if there were no approved row (R6) |
| `proposed` | Someone said in passing "this is what we always do"; confirm next time | No |
| `observed` | "We have signed something similar before"; this is evidence | No |
| `approved` | Someone with authority said "sign it this way next time", with job title and date | Yes |

Upgrade path: `template` or `proposed` → decided at the G2/G3 gate on a real contract → rewritten as `approved`, written back in the same round. If what was decided differs from the recommendation, rewrite position/fallback/walk_away and keep `source` for later comparison.

## How to ask the decision-maker at G2

The person answering is usually not a lawyer. Don't ask "do you accept this warranty?". Give **options and the consequences of each**, one question at a time:

> The buyer wants a 24-month quality warranty (given by us), but the factory gives us only 12 months (mirror: IMP-WAR-01). Three options:
> (a) Hold at 12 months: consistent with the factory, but the buyer may want another round of negotiation;
> (b) Give 18 months, with months 13–18 covering replacement only, not compensation: a good chance of closing the deal; the worst case is paying replacement costs of about [amount] ourselves;
> (c) Give 24 months, and at the same time ask the factory to extend to 24 months (for an extra [amount]): the safest, but we have to wait for the factory's reply.
> Which one?

Write the chosen option back as `approved`, in the same round.

## Index of the eighteen dimensions

These use the same codes as the scoring in `review`.

| Category | Dimension | Code |
|---|---|---|
| Legal/regulatory | Governing law and dispute resolution · IP and licensing · Confidentiality and trade secrets · Compliance (export controls, sanctions, commodity inspection, personal data) · Liability and indemnity | `LAW` `IP` `CONF` `COMP` `LIA` |
| Reputation | Publicity, co-marketing, trademark use · Ethics clauses (labour, environment, anti-bribery) | `PUB` `ETH` |
| Operations | Delivery, quality and inspection · Changes and scope · Termination, renewal, exit · Force majeure | `SLA` `CHG` `TERM` `FM` |
| People | Assignment and subcontracting · Key-person dependency · Transfer of employment liability | `ASGN` `KEY` `EMP` |
| Finance | Payment, currency, tax and duties · Refunds, deductions, liquidated damages · Price adjustment · Audit and financial transparency | `PAY` `REF` `PRICE` `AUD` |

In trade contracts, `SLA` reads as "delivery, quality and inspection", and `PRICE` includes adjustments for duties and exchange rates.

## Playbooks in this pack

| File | Position | Used for |
|---|---|---|
| `export-sale-sell.md` | Seller | Export and domestic sales: PI, sales confirmation, General Terms of Sale, buyer's PO |
| `import-purchase-buy.md` | Buyer | Import and domestic purchasing |
| `oem-quality-buy.md` | Buyer | OEM/ODM, quality agreements, tooling/moulds |
| `distribution-appoint-sell.md` | Supplier | Appointing overseas distributors, commercial agents, commission agents |
| `distribution-take-buy.md` | Distributor | Taking on distribution or agency rights in Taiwan for a foreign brand |
| `freight-logistics-buy.md` | Buyer | Freight forwarding, customs brokerage, warehousing, cargo insurance |
| `payment-lc.md` | Both sides | Payment terms, letters of credit, open-account credit |
| `nda-noncircumvention.md` | Both sides | Confidentiality and non-circumvention |

---

*Drafted by AI. Not legal advice.*
