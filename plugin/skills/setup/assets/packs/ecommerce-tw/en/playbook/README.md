---
translation_of: zh-TW
file: playbook/README
pack: ecommerce-tw@0.1.0
language: en
written_by: Claude (AI)
---

# Playbook: format and rules of use

A playbook records **the company's position**: for each type of contract and each risk dimension, what we ask for, how far we will give ground, and what we will never accept.

## Half of the e-commerce playbooks are not "negotiation"

Neither consumer terms nor marketplace terms can be negotiated. What consumer terms say is set by law and by agency announcements; what we decide is "how much more than the law we give". Marketplace terms are click-through; what we decide is "whether to join, and how to control things once we have joined". So in these two playbooks, `fallback` and `walk_away` mean something different:

| File type | position | fallback | walk_away |
|---|---|---|---|
| Negotiable contracts (suppliers, logistics, influencers) | What we ask for at the start | The furthest we will go if the other side refuses | At this point we don't sign, or we escalate |
| Consumer terms | The version we write for consumers | How much more we may give consumers (a business decision) | Breaks the law or an announcement; cannot be written |
| Marketplace terms | What to confirm before joining | Internal controls when the terms cannot be changed | At this point we don't join, or we escalate |

## What each row looks like

```
### CON-RET-01 · Seven-day cancellation right
- dimension: REF
- position: What we ask for at the start
- fallback: The furthest we will go
- walk_away: At this point we don't sign, or we escalate it as a reserved matter
- why: Why (in plain words for sales or marketing)
- law: Basis in Taiwan law; points to a row in jurisdictions/TW.md
- state: template | proposed | observed | approved
- source: ecommerce-tw@0.1.0
- approved_by: (job title, not a person's name)
- date:
```

`id` format: `<contract type>-<dimension code>-<number>`. Contract type codes: `CON` online shopping terms · `PRV` privacy notice · `MKT` marketplace seller terms · `PSP` payment · `LOG` logistics and warehousing · `KOL` influencer sponsored posts · `AFF` affiliate marketing · `SUP` purchasing and contract manufacturing · `NDA` confidentiality.

## What the statuses mean (the most important section)

| Status | Meaning | Can it support GREEN? |
|---|---|---|
| `template` | A starting point this pack provides, with reasons; the company hasn't decided yet | **No**. During triage it counts as if there were no approved row (R6) |
| `proposed` | Someone at the company said in passing "we always do this"; to be confirmed next time | No |
| `observed` | "We have signed something like this before"; it is evidence | No |
| `approved` | Someone with authority has said "this is how we will sign from now on", with a job title and date | Yes |

Upgrade path: `template` or `proposed` → decided at the G2/G3 gate on a real contract or incident → rewritten as `approved`, written back in the same turn. If what was decided differs from the suggested position, rewrite position / fallback / walk_away and keep `source` so it can be compared later.

## How to ask the decision-maker at G2

The person answering is usually not a lawyer. So don't ask "Do you accept this returns clause?" Instead, give **options and the consequences of each**, one question at a time:

> Marketing wants to put "Sale items cannot be returned" on the campaign page (triggers S1). Three options:
> (a) Don't write it; sale items still get the seven-day cancellation right: the cost is the return rate, estimated at [__]% higher;
> (b) State that only opened intimate apparel cannot be returned, and show this before checkout: fits the exceptions rules, but the checkout page has to change;
> (c) Write it as asked: the clause is void, and if someone reports it we may be ordered to correct it within a deadline and fined for each violation.
> Which do you choose?

Write the chosen option back as `approved`, in the same turn. A `template` position is only where (a), (b) and (c) come from; it is not the answer.

## Index of the eighteen dimensions

These are the same eighteen dimensions used for scoring in `review`.

| Category | Dimension | Code |
|---|---|---|
| Legal / regulatory | Governing law and dispute resolution · Intellectual property · Confidentiality · Compliance (personal data, consumer protection, advertising, regulated categories) · Liability and indemnification | `LAW` `IP` `CONF` `COMP` `LIA` |
| Reputation | Publicity, co-branding, trademark use · Morality clauses | `PUB` `ETH` |
| Operations | Service delivery and SLAs · Change and scope · Termination, auto-renewal, offboarding · Force majeure | `SLA` `CHG` `TERM` `FM` |
| People | Assignment and subcontracting · Key personnel · Employment liability pass-through | `ASGN` `KEY` `EMP` |
| Finance | Payment, currency, tax · Refunds, clawbacks, penalties · Price adjustment · Audit | `PAY` `REF` `PRICE` `AUD` |

## Playbooks in this pack

| File | Position | Use for |
|---|---|---|
| `consumer-terms-sell.md` | Seller (to consumers) | Online shopping terms, returns and exchanges, subscriptions, gift vouchers, pricing errors |
| `privacy-notice.md` | Personal data collector | Privacy notice, member data, marketing use, data sharing |
| `marketplace-seller.md` | Seller on a marketplace | Seller terms of Shopee, momo, PChome, Coupang and similar |
| `payment-logistics-buy.md` | Buyer | Payment, logistics, home delivery, warehousing, 3PL |
| `kol-affiliate.md` | Advertiser | Influencers, sponsored posts, livestreams, affiliate marketing |
| `supplier-purchase-buy.md` | Buyer | Purchasing stock, OEM/ODM, consignment |
| `nda.md` | Mutual | Confidentiality agreement |
