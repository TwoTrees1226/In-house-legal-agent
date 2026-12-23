---
translation_of: zh-TW
file: policies/contract-request
pack: ecommerce-tw@0.1.0
language: en
written_by: Claude (AI)
---

# Internal Review Process (Contracts and Go-Live Changes)

In one sentence: **anything that puts the company under an obligation to others comes in through the same entry point, leaves the same kind of record, and takes effect in the same place.**

E-commerce has one more "place where things take effect" than other industries: the back office. A contract takes effect when it is sealed or e-signed; terms, promotion rules and product claims take effect **when someone presses Publish**. So this process covers two tracks.

---

## Track 1: Contracts (purchasing, logistics, payment, influencers, platforms, corporate procurement)

```
① Requester fills in the request form ──▶ ② Legal Point Person checks three tables ──▶ ③ Approver decides ──▶ ④ Seal / e-sign / click "I agree" ──▶ ⑤ File and enter key dates
```

| Step | Who | What they do | Output |
|---|---|---|---|
| ① Request | Requester | Fill in `policies/contract-request-form.md`, attaching an **editable file** and all of the other side's attachments; for platform terms, attach the link and screenshots | Request form |
| ② Check | Legal Point Person | Ask three things, in order: (a) Does it trigger `reserved.md`? (b) Which row and which level in `matrix.md`? (c) How does it differ from the playbook? | One paragraph: who the approver is, what the differences are, and whether E1–E8 is met |
| ③ Decide | The approver listed in `matrix.md` | Decide each difference one by one; write each decision back into the playbook or an acceptance record | Approval record |
| ④ Take effect | Custodian of the company seal and representative's seal (大小章) / e-signature administrator / holder of the platform master account | **No approval record, no seal, no e-signature request, no clicking "I agree"** | Signed version |
| ⑤ File | Legal Point Person | Store the final version; enter the non-renewal notice deadline, retention release date, payment dates and collaboration go-live date in the key dates tracker | Contract index + key dates tracker |

> **Jurisdiction swap:** Company seals are a Taiwan / East Asia practice; elsewhere the control point is signatory authority (board resolution, signing policy), the e-signature platform admin and, for platform terms, whoever holds the master account.

## Track 2: Go-live changes (terms, return rules, promotions, product claims, subscriptions, order cancellations)

```
① Propose the change ──▶ ② Legal Point Person compares it with the playbook ──▶ ③ Approver decides ──▶ ④ Someone with back-office access publishes ──▶ ⑤ Save a copy of the version as published
```

| Change | decision_type | Latest time to submit |
|---|---|---|
| Shopping terms, returns and exchanges, privacy notice | `consumer.terms_change` | [FILL: 5] business days before going live |
| Promotion, lucky draw and coupon rules | `consumer.campaign` | [FILL: 2] business days before the campaign page goes live |
| Product pages and ad copy for regulated categories | `consumer.claims_copy` | [FILL: 3] business days before listing |
| Subscription, gift voucher, stored value and points rules | `consumer.prepaid_or_subscription` | At the planning stage, not just before going live |
| Cancelling an order that has already been formed | `consumer.order_cancel` | The day it is discovered, before cancelling |

**Step ⑤ matters:** once a terms page is changed, the old version is gone. In a consumer dispute, what counts is the terms "at the time of the order", so every time you publish, keep a dated copy (PDF or screenshot).

## Full process (20 or more per month)

The steps are the same, except that in ② `triage` calculates the colour, and ③ follows the G1–G6 gates of `review`:

| Colour | Meaning | Who handles it | Suggested turnaround |
|---|---|---|---|
| GREEN | Within authority, on our template, every important dimension has an `approved` position | The approver decides directly | [FILL: 1 business day] |
| YELLOW | Has deviations, but no reserved matter is triggered | Legal Point Person + approver | [FILL: 3 business days] |
| RED (unconfigured) | The legal room is missing setup, so the system can't judge | Legal Point Person fills in the setup first | — |
| RED (substantive) | Triggers a reserved matter or exceeds authority | CEO; bring in Outside Counsel when E1–E8 is met | [FILL: from 5 business days] |

**The reality of a cold start:** early in adoption almost every playbook row is `template`, so most matters will be RED (R6). That is normal. Every decision written back means one fewer RED for the next matter of the same type. If the share of REDs has not dropped after three months, the problem is that **decisions are not being written back**, not that the process is too strict.

## How turnaround time is counted

It starts **when the request form is complete**. If information is missing, the Legal Point Person lists everything that's missing **once**.

## The three questions asked most often

**"The campaign starts tomorrow. Can we go live first and review later?"** No. What you can do: send only the few sentences in doubt, and ask the approver to decide the same day. The real fix is to **send it when you schedule the campaign**.

**"Platform terms can't be changed, so why send them?"** Because what's being decided is "do we accept them", and someone needs to know what we have accepted.

**"It's just a quote, or something agreed in LINE. Does that need sending too?"** Yes. A contract doesn't need to be in writing to be formed (Civil Code (民法) art. 153, EC-40); an influencer saying "OK, let's do it" in LINE may count too.

## After signing and after going live

The key dates tracker should record at least:

| Field | Example |
|---|---|
| Contract or change | An influencer collaboration, March 2027 |
| Location of approval record | [link] |
| Location of final version or version as published | [link] |
| Non-renewal notice deadline | **Expiry date minus the notice period**, not the expiry date |
| Content licence expiry date | Take the ad creative down before it expires |
| Retention release date | |
| Other obligations and owners | e.g., monthly reconciliation of cash-on-delivery payments collected, Finance |

The plugin itself does not run on a schedule, so put reminders **somewhere you look every day**: a shared company calendar, or due-date reminders in your project management tool. [FILL: where reminders live]
