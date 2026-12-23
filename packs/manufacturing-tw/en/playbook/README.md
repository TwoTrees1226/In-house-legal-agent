---
translation_of: zh-TW
file: playbook/README
pack: manufacturing-tw@0.1.0
language: en
written_by: Claude (AI)
---

# Playbook: format and rules of use

A playbook records **the company's position**: for each type of contract and each risk dimension, what we ask for at the start, how far we will give ground, and what we will never accept.

## What each row looks like

```
### CPO-LIA-01 · Liability cap
- dimension: liability & indemnification
- position: What we ask for at the start
- fallback: The furthest we will go if the other side refuses
- walk_away: At this point we don't sign, or we escalate it as a reserved matter
- why: Why (in words that sales and purchasing understand)
- law: Basis in Taiwan law; points to a row in jurisdictions/TW.md
- state: template | proposed | observed | approved
- source: manufacturing-tw@0.1.0
- approved_by: (job title, not a person's name)
- date:
```

`id` format: `<contract type>-<dimension code>-<number>`. Contract type codes: `CPO` customer purchase orders and framework supply · `OEM` OEM / ODM contract manufacturing · `QA` quality agreements and warranty · `MAT` buying raw materials and components · `OUT` outsourced processing · `EQP` equipment purchase, installation and maintenance · `NDA` confidentiality.

## What the statuses mean (the most important section)

| Status | Meaning | Can it support GREEN? |
|---|---|---|
| `template` | A starting point this pack provides, with reasons; the company hasn't decided yet | **No**. During triage it counts as if there were no approved row (R6) |
| `proposed` | Someone at the company said in passing "we always do this"; to be confirmed next time | No |
| `observed` | "We have signed something like this before"; it is evidence | No |
| `approved` | Someone with authority has said "we will sign this again", with a job title and date | Yes |

Upgrade path: `template` or `proposed` → decided at the G2/G3 gate on a real contract → rewritten as `approved`, written back in the same turn. If what was decided differs from the suggested position, rewrite position / fallback / walk_away and keep `source` so it can be compared later.

## How to ask the decision-maker at G2

The person answering is usually the owner or the plant manager, not a lawyer. So don't ask "Do you accept this indemnity clause?" Instead, give **options and the consequences of each**, one question at a time:

> The customer wants us to pay line-stop charges (停線費) for any delay, with no cap (triggers S1). Three options:
> (a) Hold firm that line-stop charges fall under the same 10% cap as the late-delivery penalty: most likely to be accepted, but the customer's buyer may need to take it up the chain;
> (b) Fall back to a separate cap for line-stop charges, at 50% of the price of that shipment: good chance of closing; worst case we pay about [amount];
> (c) Don't give ground and bring in outside counsel (E1): safest, but costs about an extra week plus legal fees.
> Which do you choose?

Write the chosen option back as `approved`, in the same turn. A `template` position is only where (a), (b) and (c) come from; it is not the answer.

## The eighteen dimensions and what they mean in manufacturing

The playbook's categories and the scoring in `review` use the same eighteen dimensions, so a risk and a position row match up directly. Here is how the terms map onto manufacturing:

| Category | Dimension | Code | In manufacturing this is usually |
|---|---|---|---|
| Legal / regulatory | Governing law and dispute resolution · IP ownership and licensing · Confidentiality and trade secrets · Compliance · Liability and indemnification | `LAW` `IP` `CONF` `COMP` `LIA` | Ownership of drawings and processes, moulds/tooling, RoHS / REACH, export control, product liability |
| Reputation | Publicity, co-marketing, trademark use · Morality clauses | `PUB` `ETH` | Use of the brand owner's trademarks, supplier codes of conduct |
| Operations | Service delivery and SLAs · Change control and scope creep · Termination, auto-renewal, offboarding · Force majeure and business continuity | `SLA` `CHG` `TERM` `FM` | **Delivery dates, quality, acceptance**, engineering change notices (ECN), order cancellation, raw material shortages |
| People | Assignment and subcontracting · Key personnel dependency · Employment liability pass-through | `ASGN` `KEY` `EMP` | Subcontracting, occupational safety duties when contractors work inside the plant |
| Finance | Payment, currency, tax · Refunds, clawbacks, penalties · Price adjustment · Audit and financial transparency | `PAY` `REF` `PRICE` `AUD` | Payment terms in days after month-end, **late-delivery and quality penalties**, raw material price adjustment, annual price-down (年降), customer audits |

Each playbook covers only the dimensions that **actually come up** for that contract type. Dimensions not covered must still be scanned during triage; a gap there is R6.

## Playbooks in this pack

| File | Position | Use for |
|---|---|---|
| `customer-po-sell.md` | Seller | Customer purchase orders, general purchasing conditions, framework supply agreements |
| `oem-odm-sell.md` | Seller | OEM / ODM contract manufacturing, development and moulds/tooling |
| `quality-warranty-sell.md` | Seller | Quality agreements, warranty, recalls and epidemic failures |
| `materials-buy.md` | Buyer | Buying raw materials and components |
| `outsourced-processing-buy.md` | Buyer (the party ordering the work) | Outsourced processing (委外加工), subcontracted process steps |
| `equipment-buy.md` | Buyer | Equipment purchase, installation, trial runs, maintenance |
| `nda.md` | Mutual | Confidentiality agreements (drawings, samples, processes) |

Delivery-date terms run across three playbooks (`CPO`, `MAT`, `OUT`), and the numbers in all three must be read together. See `policies/delay-cascade.md`.

---

*Drafted by AI. Not legal advice.*
