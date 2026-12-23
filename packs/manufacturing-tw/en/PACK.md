---
translation_of: zh-TW
file: PACK
pack: manufacturing-tw
industry: Taiwan small and medium-sized manufacturers (about 20–300 people, make-to-order or contract manufacturing, no dedicated in-house lawyer)
language: en
jurisdiction: TW
version: 0.1.0
status: draft
written_by: Claude (AI)
verified_date: 2026-12-11
review_date: 2027-06-11
---

# Industry Template Pack: Taiwan Small and Medium-Sized Manufacturers

This pack gives a factory with no lawyer a starting point, in a single afternoon, for five things: who can sign what, what must never be signed on your own authority, where to hold the line on seven common contracts, how to stop a delivery delay from multiplying losses down the chain, and how contracts get sent for review.

It is not a standard answer to copy word for word. It is **a starting point with sources, which you are free to overturn**. Every row only counts once someone in the company with the authority to do so has confirmed it.

---

## 1. Why manufacturing needs its own pack

We got here from three questions, not from "manufacturing is a big industry":

| Question | Reasoning |
|---|---|
| **Where is contract risk concentrated in manufacturing?** | Not in clause wording, but in **time and physical goods**. The delivery date on one customer purchase order depends on the delivery dates of three to five upstream suppliers. One delay, and the downstream liquidated damages and line-stop charges build up day by day, while what you can recover from upstream is often only a small part of the price of the goods. The software pack does not deal with this at all. |
| **What do manufacturers actually sign?** | By volume, it is not "contracts" but **purchase orders and order confirmations**. Only a few kinds of contract carry real weight: the customer's master purchase agreement or supplier manual, OEM / ODM agreements, quality agreements, long-term raw material contracts, outsourced processing, equipment purchases, and NDAs. Seven kinds, and this pack writes a position for each. |
| **What duties does the law place directly on a factory?** | Contractor management under the Occupational Safety and Health Act, joint liability for entrusted waste disposal under the Waste Disposal Act, manufacturer's liability under the Consumer Protection Act, and export controls. **A contract cannot push these duties away**; they can only be kept under control by contracts that work together with your processes. That is why this pack has one reserved matter specific to manufacturing (S2). |

**The counter-argument, stated up front:** many small and medium-sized manufacturers never sign a master agreement at all. They do business on purchase orders, quotations and long relationships. So the focus of this pack is **not** "turn every deal into a contract", but three smaller things:

1. **Confirming a delivery date is a decision**: before you give a customer a delivery date, confirm with your upstream suppliers first. This works better than any liquidated damages clause. See `policies/delay-cascade.md`.
2. **Align upstream and downstream**: the liquidated damages, notice periods and warranty periods you promise customers should line up with what you can claim back from upstream, or at least you should know how big the gap is.
3. **The seal is the gate**: however well the authority matrix is written, it is useless if anyone can stamp a department seal.

> **Jurisdiction swap:** Company and department seals are a Taiwan / East Asia practice; elsewhere the control point is signatory authority (board resolution, signing policy) and the e-signature platform admin.

---

## 2. How the contract types were chosen

We worked backwards from "where does money flow out", instead of listing every possible contract:

| Where money is lost | Matching contract | File in this pack |
|---|---|---|
| Delivery delays, downstream penalties, line-stop charges | Customer purchase orders and master purchase agreements (seller) | `playbook/customer-po-sell.md` |
| Development work taken away, tooling held back, orders moved to another supplier | OEM / ODM agreements (seller) | `playbook/oem-odm-sell.md` |
| Quality problems, batch defects, recalls | Quality agreements and warranty (seller) | `playbook/quality-warranty-sell.md` |
| Raw material shortages, price rises, specs quietly changed | Raw material purchasing (buyer) | `playbook/materials-buy.md` |
| Processor delays, yield loss, missing material, drawings leaking out | Outsourced processing (buyer) | `playbook/outsourced-processing-buy.md` |
| Equipment delays, acceptance disputes, on-site safety | Equipment purchase and installation (buyer) | `playbook/equipment-buy.md` |
| Drawings and processes leaking out | Non-disclosure agreements | `playbook/nda.md` |

**Left out on purpose:** distribution and agency agreements (most small and medium-sized manufacturers do not run sales channels; those belong to the e-commerce and trading template packs), full employment contracts, factory leases, financing and investment documents, and government procurement tenders. When these come up, handle them under the outside counsel triggers in `authority/matrix.md`.

---

## 3. First, an honest question: how much do you need?

The `setup` principle: **if you sign fewer than about 20 contracts a month, do not install the full triage system.**

Manufacturers need to be careful about how they count: **ordinary purchase orders issued or accepted on your own terms do not count as "contracts"**. Under `sell.po.our_terms` and `buy.materials.po` in `authority.toml`, managers decide those directly, and they do not go through the legal process. What you count is: customers' master agreements, supplier manuals, quality agreements, contract manufacturing agreements, purchase orders with changed terms, outsourced processing and equipment contracts, and NDAs.

Most small and medium-sized manufacturers are below that line. So this pack can be used in two ways:

| Mode | Fits | Which files |
|---|---|---|
| **Light mode** | < 20 per month | `authority/matrix.md`, `authority/reserved.md`, `policies/delay-cascade.md`, `policies/non-lawyer-guide.md`, the "Light process" in `policies/contract-request.md`, and `playbook/` when needed |
| **Full mode** | 20–100 per month | All of them, connected to the triage and gates of `triage` and `review` |

Light mode is not a cut-down version. The approval authority matrix, the reserved matters list and the delivery delay cascade guide are three documents that a company of any size should have.

---

## 4. What is in this pack

```
manufacturing-tw/en/
├── PACK.md                                ← this file
├── authority/
│   ├── authority.toml                     ← who may decide, by contract type and amount (code reads this)
│   ├── reserved.toml                      ← reserved matters R1–R6, S1–S2: switches and numbers (code reads this)
│   ├── escalation.toml                    ← when to check with legal and when to ask a lawyer
│   ├── matrix.md                          ← how to read the authority matrix, how to count amounts, who acts as legal with no lawyer
│   └── reserved.md                        ← reserved matters explained, with reasons
├── bu/all.md                              ← company posture (seller / buyer / both) and who signs for the company
├── playbook/
│   ├── README.md                          ← row format, the four states, what the eighteen dimensions mean in manufacturing
│   ├── customer-po-sell.md                ← customer purchase orders and master purchase agreements (seller)
│   ├── oem-odm-sell.md                    ← OEM / ODM (seller)
│   ├── quality-warranty-sell.md           ← quality agreements and warranty (seller)
│   ├── materials-buy.md                   ← raw material and component purchasing (buyer)
│   ├── outsourced-processing-buy.md       ← outsourced processing (buyer)
│   ├── equipment-buy.md                   ← equipment purchase and installation (buyer)
│   └── nda.md                             ← non-disclosure agreements
├── policies/
│   ├── delay-cascade.md                   ← the cascade risk of delivery delays: six tools (the core of this pack)
│   ├── contract-request.md                ← internal contract request and review process (draft)
│   ├── contract-request-form.md           ← contract request form (draft)
│   └── non-lawyer-guide.md                ← one-page guide for non-legal colleagues (draft)
└── jurisdictions/
    ├── TW.md                              ← Taiwan legal basis (shared TW- ids plus new ids from TW-301) (article numbers, what happens when a clause fails, verification dates)
    └── public-models.md                   ← government model contracts and guidelines referred to (agency, date, where used)
```

**Numbers live in one place.** Amount thresholds, approvers and reserved-matter numbers are in the `.toml` files; `matrix.md` and `reserved.md` only explain the reasons. Where they differ, the `.toml` file wins and the explanation is corrected.

---

## 5. How it goes into a room

This pack is **seed data layered on top of a room**, not a new room.

1. After `setup` creates the room, it asks whether to use an industry pack; if this one is chosen, it copies `manufacturing-tw/en/` over the room, whole.
2. `setup` then asks four things: the X and Y amount thresholds for selling and for buying, who the Legal Point Person is, who keeps the company seal and representative's seal (大小章) and the department seals (部門章), and the S1 numbers for delivery dates and liquidated damages. Only once these are filled in does `authority.toml` change to `status = "configured"`; until then every contract is RED.
3. Hold one adoption meeting (see section 6) and move the rows you want to use from `template` to `approved`.

**Why every row is `template`:** nobody at the company has actually owned an imported position, and sales will treat every line as something they can give away.

| State | Meaning | Can it support GREEN? |
|---|---|---|
| `template` | A starting position supplied by this pack, with Taiwan-law reasoning; the company has not yet decided whether to hold it | **No.** Triage treats it as if there were no approved row, which triggers R6 |
| `proposed` | Someone at the company said "we always do this"; to be confirmed next time | No |
| `observed` | "We have signed something like this before": evidence, not a decision | No |
| `approved` | Someone with authority said "we will sign this again", with their job title and the date recorded | Yes |

---

## 6. Adoption meeting (about 2 hours)

Attendees: General Manager, Head of Sales, Head of Purchasing, Head of Production Control, Head of Quality Assurance, Finance.

1. **Approval authority matrix**: fill in the amount thresholds and the approver for each row (30 minutes).
2. **Reserved matters**: delete those that don't apply and set the S1 numbers (daily cap on liquidated damages, total cap, delivery buffer days, months of forecast the customer is responsible for) (20 minutes).
3. **Delivery delay cascade**: using the gap table in section 4 of `policies/delay-cascade.md`, pick your three biggest customers and fill in one line for each: what you promise them, and what you can claim back from upstream (40 minutes). This is the step that most often changes people's minds.
4. **Playbook**: go through only the REF, TERM and LIA rows in `customer-po-sell.md` and the LIA rows in `quality-warranty-sell.md`. Where you agree, change the row to `approved` and record the approver's job title and the date; where you are unsure, leave it as `template` (30 minutes).

Do **not try to decide every other row in the meeting at once**. Wait until real contracts arrive, decide row by row, and write the decision back.

---

## 7. What you must fill in yourselves

Marked throughout with `[FILL: …]` or `0`. The minimum:

- [ ] The full legal name of the contracting entity, its tax ID (Unified Business Number, 統一編號) and its legal representative (`bu/all.md`)
- [ ] Company posture: `sell`, `buy` or `both`
- [ ] The X and Y amount thresholds in the approval authority matrix, and the approver's job title for each row
- [ ] Who keeps the company seal and representative's seal, the department seals, and the e-signature platform (**this is where the authority matrix is actually enforced**)
- [ ] The S1 numbers: daily cap on liquidated damages, total cap, delivery buffer days, months of forecast the customer is responsible for
- [ ] Safety Officer and Environmental Officer (S2)
- [ ] Outside counsel and accountant you work with
- [ ] Whether the articles of incorporation allow the company to give guarantees (Company Act art. 16)

> **Jurisdiction swap:** Company Act art. 16 has no general equivalent in the US or UK; check the company's articles, board authority and corporate benefit instead.

---

## 8. Limitations, stated plainly

- **This pack was drafted with AI help and is not legal advice.** The statutes cited are checked leads, not advice for any specific case. Check each against the current official text before relying on it, and buy an outside lawyer's opinion where `authority/matrix.md` says to.
- The Civil Code articles were checked against the Ministry of Justice's own laws and regulations retrieval system (amendment date 115-08-17 (2026-08-17)), not the Laws & Regulations Database of the Republic of China (Taiwan). Rows marked `[VERIFY]` must be checked again before use.
- The full text of the latest edition (1141230, i.e. 2025-12-30) of the Public Construction Commission's model contract for the procurement of goods could not be read at the time of writing. The article numbers and figures this pack cites are taken from a reissued text of the ROC year 109 (2020) edition; see `jurisdictions/public-models.md`.
- The Occupational Safety and Health Act was amended on 114-12-19 (2025-12-19), effective 115-07-01 (2026-07-01); the Waste Disposal Act was amended on 115-07-15 (2026-07-15). Older contractor management and entrusted waste disposal documents may now have the wrong article numbers and content.
- Whether contracts signed only electronically need stamp tax is unresolved (TW-20); confirm with your accountant.
- This pack does not cover: distribution and agency, full employment contracts, factory leases, financing and investment documents, government procurement tenders, or terms for selling directly to consumers.

*Drafted by AI. Not legal advice.*
