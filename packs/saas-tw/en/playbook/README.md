---
translation_of: zh-TW
file: playbook/README
pack: saas-tw
language: en
---

# Playbook: format and rules of use

A playbook records **the company's position**: for each type of contract and each risk dimension, what we ask for, how far we will give ground, and what we will never accept.

## What each row looks like

```
### SUB-LIA-01 · Liability cap
- dimension: liability & indemnification
- position: What we ask for at the start
- fallback: The furthest we will go if the other side refuses
- walk_away: At this point we don't sign, or we escalate it as a reserved matter
- why: Why (in plain words for the sales team)
- law: Basis in Taiwan law; points to a row in jurisdictions/TW.md
- state: template | proposed | observed | approved
- source: saas-tw@0.1.0
- approved_by: (job title, not a person's name)
- date:
```

`id` format: `<contract type>-<dimension code>-<number>`. Contract type codes: `SUB` our own subscription terms · `CPP` customer's procurement paper · `DPA` personal data processing agreement · `NDA` confidentiality · `VND` buying SaaS / cloud · `CTR` outsourcing and freelancers.

## What the statuses mean (the most important section)

| Status | Meaning | Can it support GREEN? |
|---|---|---|
| `template` | A starting point this pack provides, with reasons; the company hasn't decided yet | **No**. During triage it counts as if there were no approved row (R6) |
| `proposed` | Someone at the company said in passing "we always do this"; to be confirmed next time | No |
| `observed` | "We have signed something like this before"; it is evidence | No |
| `approved` | Someone with authority has said "we will sign this again", with a job title and date | Yes |

Upgrade path: `template` or `proposed` → decided at the G2/G3 gate on a real contract → rewritten as `approved`, written back in the same turn. If what was decided differs from the suggested position, rewrite position / fallback / walk_away and keep `source` so it can be compared later.

## How to ask the decision-maker at G2

The person answering is usually not a lawyer. So don't ask "Do you accept this indemnity?" Instead, give **options and the consequences of each**, one question at a time:

> The customer wants us to take unlimited liability for data breaches (triggers R1). Three options:
> (a) Hold firm on a cap of 12 months' fees: most likely to be accepted, but this customer may need another round of negotiation;
> (b) Fall back to a separate cap of 3x for data breaches: good chance of closing; worst case we pay about [amount];
> (c) Don't give ground and bring in outside counsel (E1): safest, but costs about an extra week plus legal fees.
> Which do you choose?

Write the chosen option back as `approved`, in the same turn. A `template` position is only where (a), (b) and (c) come from; it is not the answer.

## Index of the eighteen dimensions

The playbook's categories and the scoring in `review` use the same eighteen dimensions, so a risk and a position row match up without translation.

| Category | Dimension | Code |
|---|---|---|
| Legal / regulatory | Governing law and dispute resolution · IP ownership and licensing · Confidentiality and trade secrets · Compliance (personal data, export control, anti-money laundering) · Liability and indemnification | `LAW` `IP` `CONF` `COMP` `LIA` |
| Reputation | Publicity, co-marketing, trademark use · Morality clauses | `PUB` `ETH` |
| Operations | Service delivery and SLAs · Change control and scope creep · Termination, auto-renewal, offboarding · Force majeure and business continuity | `SLA` `CHG` `TERM` `FM` |
| People | Assignment and subcontracting · Key personnel dependency · Employment liability pass-through | `ASGN` `KEY` `EMP` |
| Finance | Payment, currency, tax · Refunds, clawbacks, penalties · Price adjustment · Audit and financial transparency | `PAY` `REF` `PRICE` `AUD` |

Each playbook covers only the dimensions that **actually come up** for that contract type. Dimensions not covered must still be scanned during triage; a gap there is R6.

## Playbooks in this pack

| File | Position | Use for |
|---|---|---|
| `saas-subscription-sell.md` | Seller | Our own subscription terms |
| `customer-paper-sell.md` | Seller | A contract or procurement terms the customer provides |
| `dpa-processor.md` | Seller (we are the processor) | Personal data processing terms the customer asks for |
| `nda.md` | Mutual | Confidentiality agreement |
| `vendor-saas-buy.md` | Buyer | Buying SaaS, cloud |
| `contractor-dev-buy.md` | Buyer | Outsourced development, freelancers, consultants |
