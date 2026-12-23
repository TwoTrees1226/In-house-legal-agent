---
translation_of: zh-TW
pack: saas-tw
industry: Taiwan B2B SaaS / software services startups (about 10–150 people, no dedicated in-house lawyer)
language: en
jurisdiction: TW
version: 0.1.0
status: draft
written_by: Claude (AI)
verified_date: 2026-12-11
review_date: 2027-06-11
---

# Industry Template Pack: Taiwan B2B SaaS / Software Startups

This pack gives a software team with no lawyer a starting point, in a single afternoon, for four things: who can sign what, what must never be signed, where to hold the line on common contracts, and how contracts get sent for review.

It is not a "standard answer" to copy word for word. It is **a starting point with sources, which you are free to overturn**. Every row only counts once someone in the company with the authority to do so has confirmed it.

---

## 1. Why B2B SaaS is the first industry

We got here from three questions, not from "which industry is biggest":

| Question | Reasoning |
|---|---|
| **Where are the most teams that "have contracts but no lawyer"?** | Software companies of 30–100 people almost never have a dedicated lawyer, yet every month they sign customer subscriptions, customers' purchasing terms, DPAs, NDAs, cloud and outsourcing contracts. The volume is big enough and the pain is real. |
| **How repetitive are the contracts?** | Very. Over 70% of the volume falls into six contract types: our own subscription terms, the customer's purchasing version, personal data processing agreements (DPAs), NDAs, vendor SaaS / cloud, and outsourced development and freelancers. Clause structures are very similar across companies, so one set of positions can be reused by many teams. |
| **Where is our existing advantage?** | The people who use this plugin are themselves teams that use Claude and GitHub, so the distribution channel naturally overlaps with the first industry. SaaS contracts carry many dated obligations (SLAs, security incident notices, renewal notices), which the obligations register is built to track. A legal background fills in the Taiwan-law issues that English SaaS templates (Common Paper, Bonterms, etc.) do not address at all. |

**The counter-argument, stated up front:** SaaS is the most crowded industry, and English templates are everywhere. So the value of this pack **is not in clause wording**. It is in two things English templates do not do:

1. **Where Taiwan law "breaks" a clause**: for example, code written by an outsourced developer belongs to the developer for copyright (economic rights) purposes unless agreed otherwise (Copyright Act (著作權法) art. 12); a company generally may not act as a guarantor (Company Act (公司法) art. 16); liability for intentional acts or gross negligence cannot be excluded in advance (Civil Code (民法) art. 222). Copy American-style clauses as they are, and they fail exactly when you need them most.
2. **Authority routing**: who may accept which risk, not just whether a clause is well written.

> **Jurisdiction swap:** Company Act art. 16 has no general equivalent in the US or UK; check the company's articles, board authority and corporate benefit instead.

**If you want to switch industries**, the next candidate is "project-based software / digital agencies" (works contracts, copyright ownership, acceptance disputes), followed by "cross-border e-commerce brands" (standard-form contracts and distance sales under the Consumer Protection Act (消費者保護法)).

---

## 2. First, an honest question: how much do you need?

The `setup` principle: **if you sign fewer than about 20 contracts a month, do not install the full triage system.** Classifying will take longer than reading the contracts.

Most SaaS teams without a lawyer are below that line. So this pack can be used in two ways:

| Mode | Fits | Which files |
|---|---|---|
| **Light mode** | < 20 per month | `authority/matrix.md`, `authority/reserved.md`, `policies/non-lawyer-guide.md`, the "Light process" in `policies/contract-request.md`, and `playbook/` when needed |
| **Full mode** | 20–100 per month | All of them, connected to the triage and gates of `triage`, `review` and `review` |

Light mode is not a cut-down version. The approval authority matrix and the reserved matters list are two documents that a company of any size should have.

---

## 3. What is in this pack

```
saas-tw/en/
├── PACK.md                           ← this file
├── authority/
│   ├── authority.toml                ← who may decide, by contract type and amount (code reads this)
│   ├── reserved.toml                 ← reserved matters R1–R6, S1–S2: switches and numbers (code reads this)
│   ├── escalation.toml               ← when to check with legal and when to ask a lawyer
│   ├── matrix.md                     ← how to read the authority matrix, how to count amounts, who acts as legal with no lawyer
│   └── reserved.md                   ← reserved matters explained, with reasons
├── bu/all.md                         ← company posture (buyer / seller)
├── playbook/
│   ├── README.md                     ← row format, the four states, index of the eighteen dimensions
│   ├── saas-subscription-sell.md     ← our own subscription terms (seller)
│   ├── customer-paper-sell.md        ← customer's purchase contract / purchasing terms (seller)
│   ├── dpa-processor.md              ← personal data processing (we are the processor)
│   ├── nda.md                        ← non-disclosure agreements
│   ├── vendor-saas-buy.md            ← buying SaaS / cloud (buyer)
│   └── contractor-dev-buy.md         ← outsourced development and freelancers (buyer)
├── policies/
│   ├── contract-request.md           ← internal contract request and review process (draft)
│   ├── contract-request-form.md      ← contract request form (draft)
│   └── non-lawyer-guide.md           ← one-page guide for non-legal colleagues (draft)
└── jurisdictions/TW.md               ← Taiwan legal basis (article numbers, what happens when a clause fails, items to verify)
```

**Numbers live in one place.** Thresholds, approvers and reserved-matter numbers are in the `.toml` files; `matrix.md` and `reserved.md` only explain the reasons. Where they differ, the `.toml` file wins and the explanation is corrected.

---

## 4. How it goes into a room

This pack is **seed data layered on top of a room**, not a new room.

1. After `setup` creates the room, it asks whether an industry pack fits; if this one is chosen, it copies `saas-tw/en/` over the room, whole.
2. `setup` then asks three things: the X and Y thresholds for selling and for buying, who the Legal Point Person is, and who keeps the company seals. Only then does `authority.toml` change to `status = "configured"`; until then every contract is RED.
3. Hold one "adoption meeting" (see section 5) and move the rows you want to use from `template` to `approved`.

**Why every row is `template`:** nobody at the company has actually owned an imported position, and sales will treat every line as something they can give away. So this pack's positions are only a starting point:

| State | Meaning | Can it support GREEN? |
|---|---|---|
| `template` | A starting position supplied by this pack, with Taiwan-law reasoning; the company has not yet decided whether to hold it | **No.** Triage treats it as "no approved row", which triggers R6 |
| `proposed` | Someone at the company said in passing "we always do this"; to be confirmed next time | No |
| `observed` | "We have signed something like this before" — evidence, not a decision | No |
| `approved` | Someone with authority said "we will sign this again", with the person and date recorded | Yes |

`template` has only one use: at G2, it saves the reviewer from proposing a position from scratch. It gives "a good starting point for the question", not "the answer".

---

## 5. Adoption meeting (about 90 minutes)

Do this once, in either light or full mode. Attendees: CEO, head of operations or finance, head of sales, head of engineering.

1. **Approval authority matrix**: fill in the three amount thresholds and the approver for each row (30 minutes).
2. **Reserved matters**: delete those that don't apply and set the numbers in square brackets. Do not add more than two (15 minutes).
3. **Playbook**: go through only three categories of rows — liability cap, data, termination — and only in two files, "our own subscription terms" and "customer's purchasing version". If you agree, change it to `approved` and record the approver's job title and the date; if you disagree, change it and then approve it; if you are unsure, leave it as `template` (45 minutes).

Do **not try to decide every other row in the meeting**. Wait until real contracts arrive, decide row by row at the G2 / G3 gates, and write the decision back. That is how the room grows into "your own judgment".

---

## 6. What you must fill in yourselves

Marked throughout with `[FILL: …]`. The minimum:

- [ ] The full legal name of the contracting entity, its tax ID (Unified Business Number, 統一編號) and its chairman (legal representative)
- [ ] Company posture: mainly `sell`, or `both` (see `bu/all.md`)
- [ ] The X and Y amount thresholds in the approval authority matrix, and the approver's job title for each row
- [ ] Who keeps the company seal and representative's seal (大小章) and who administers the e-signature platform (**this is where the authority matrix is actually enforced**)
- [ ] The numbers in square brackets in the reserved matters
- [ ] Data Protection Lead (who receives breach reports, who answers DPAs)
- [ ] Outside counsel you work with (the target and budget for `advice.engage_external`)
- [ ] Whether the articles of incorporation allow the company to give guarantees (Company Act art. 16)

> **Jurisdiction swap:** Company seals (大小章) are a Taiwan / East Asia practice; elsewhere the control point is signatory authority (board resolution, signing policy) and the e-signature platform admin.

---

## 7. Limitations, stated plainly

- **This pack was drafted with AI and is not legal advice.** The statutes cited are leads checked on paper, not advice for any specific case. Check each against the official text before relying on it, and buy an outside lawyer's opinion where `authority/matrix.md` says to.
- Whether contracts signed only electronically need stamp tax is unresolved (TW-20); confirm with your accountant.
- For who plays "legal" when there is no lawyer, and when outside counsel must be bought, see "No-lawyer mode" in `authority/matrix.md`.
- Statutes get amended and renumbered. Every row in `jurisdictions/TW.md` has a verification date; for rows marked `[VERIFY]`, check the current text in the Laws & Regulations Database of the Republic of China (Taiwan) (全國法規資料庫) before use.
- The Personal Data Protection Act (個人資料保護法, PDPA) was amended again in 2025 (adding a breach notification duty, among other things). For the effective date and the transitional arrangements for the Personal Data Protection Commission taking over supervision, rely on official announcements.
- This pack does not cover: full employment contracts, investment and equity documents, government procurement contracts, or full B2C consumer terms (it only flags Consumer Protection Act differences where needed).
