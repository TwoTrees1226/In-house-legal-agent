---
translation_of: zh-TW
pack: trade-tw
industry: Taiwan import/export trading companies (about 5–150 people, no dedicated legal staff; exporters, importers, triangular traders, agents for foreign brands)
language: en
jurisdiction: TW
version: 0.1.0
status: draft
written_by: Claude (AI)
verified_date: 2026-12-11
review_date: 2027-06-11
---

# Industry Template Pack: Taiwan Import/Export Trading

This pack gives a trading company with no legal staff four things in a single afternoon: who can sign what, what must not be signed, where to hold the line on common contracts, and how contracts get sent for review.

It is not a "standard answer" to copy. It is **a starting point with sources, which you can overturn**. Every row only counts once someone in the company with the authority to do so has confirmed it.

---

## 1. First, a conclusion you may not want to hear: public model contracts don't help much

We compared, one by one, all 96 "standard-form contract templates" (定型化契約範本) published by the Department of Consumer Protection, Executive Yuan (catalogue read on 2026-12-11). **Almost all of them are consumer contracts**: travel, renting a home, cram schools, gyms, car purchases. Not one covers business-to-business international sales, distribution, freight forwarding or letters of credit. The "mandatory and prohibited provisions for standard-form contracts" (定型化契約應記載及不得記載事項) are of the same nature.

So this pack is anchored not on public model contracts but on three things:

| Anchor | Where it is used |
|---|---|
| **Taiwan law**: the Civil Code (民法) on sale, freight forwarding and commercial agents; the Maritime Act (海商法); the Foreign Trade Act (貿易法); the Consumer Protection Act (消費者保護法); the Fair Trade Act (公平交易法); the Act Governing the Choice of Law in Civil Matters Involving Foreign Elements (涉外民事法律適用法); the Arbitration Act (仲裁法) | The `law` field of every playbook row, pointing to `jurisdictions/TW.md` |
| **Documents published by the authorities**: the Public Construction Commission (PCC)'s "Procurement of Goods model contract"; the export control documents and dispute-handling guidance of the International Trade Administration, Ministry of Economic Affairs; the Taiwan Intellectual Property Office (TIPO)'s trade secret guidance | Selling to the government (R5), export control (S1), NDAs |
| **International rules in common use**: CISG, Incoterms® 2020, UCP 600 | Export sales, payment and letters of credit |

For the full list, the issuing bodies, the dates and which file each one is used in, see `sources.md`.

---

## 2. Why these eight contract types

We did not start from "what do trading companies usually sign". We started from "how do trading companies make money, and how do they lose it".

**A trading company earns the spread between its buying price and its selling price, and usually owns no factory.** So its legal risk has a shape other industries don't have:

1. **Back-to-back mismatch.** If what you promise your buyer (a two-year quality warranty, late-delivery penalties, delivery at destination) is more than what your supplier promises you, you are caught in the middle. The most common version: the export contract is governed by the CISG, and the buyer has up to two years to give notice of defects (CISG §39 II); the import or domestic purchase is governed by the Taiwan Civil Code, so you must "inspect promptly and notify immediately", or you are deemed to have accepted the goods (Civil Code §356), and the right to rescind or reduce the price lapses six months after notice (Civil Code §365). By the time the buyer comes after you, you can no longer go after the supplier.
2. **Money you can't collect.** A trading company's biggest single loss usually isn't a badly worded clause. It is a buyer who doesn't pay, a letter of credit refused over discrepancies, or a spoofed email that tricks you into changing the bank account for payment.
3. **Export control carries criminal liability.** Exporting Strategic High-Tech Commodities (SHTC) to a controlled area without a permit can be punished by up to five years in prison (Foreign Trade Act §27). This is not a "negotiating position". It is something you can only screen for, never concede.
4. **The importer is treated as the manufacturer.** A business operator that imports goods is deemed the designer, producer and manufacturer of those goods (Consumer Protection Act §9; Civil Code §191-1 IV). When a foreign supplier's product goes wrong, Taiwan consumers sue you.
5. **Your channel gets taken away or bypassed.** An importer that represents a foreign brand builds the market, then loses the agency. A trader who brokers a deal gets cut out as the buyer and the factory deal with each other directly.

These five risks map to eight contract types, ranked by volume and exposure:

| # | Contract | Our side | Risks addressed | File |
|---|---|---|---|---|
| 1 | Export / domestic sales: quotations, sales confirmations, General Terms of Sale, buyers' purchase orders | Seller | 1, 2, 3 | `playbook/export-sale-sell.md` |
| 2 | Import / domestic purchasing: purchase orders, suppliers' terms of sale | Buyer | 1, 4 | `playbook/import-purchase-buy.md` |
| 3 | OEM / ODM manufacturing, quality agreements, tooling | Buyer | 1, 4, 5 | `playbook/oem-quality-buy.md` |
| 4 | Appointing overseas distributors, agents, commission agents | Supplier | 5, 3 | `playbook/distribution-appoint-sell.md` |
| 5 | Obtaining distribution or agency rights in Taiwan for a foreign brand | Distributor | 5, 4 | `playbook/distribution-take-buy.md` |
| 6 | Freight forwarding, customs brokerage, warehousing, cargo insurance | Buyer | 1, 2 | `playbook/freight-logistics-buy.md` |
| 7 | Payment terms and letters of credit (both directions) | Both | 2 | `playbook/payment-lc.md` |
| 8 | Confidentiality and non-circumvention agreements | Both | 5 | `playbook/nda-noncircumvention.md` |

**Deliberately left out:** employment contracts, investment and loan documents, full consumer terms (left to the e-commerce pack), and government procurement tender documents themselves (only flagged under R5).

**The opposing view, stated up front:** many small traders sign only a few "contracts" a year; everything else is purchase orders, proforma invoices (PI) and email exchanges. So the most useful part of this pack may not be the playbooks but three small things: a set of General Terms of Sale printed on the back of every PI, a credit limit table, and an export screening checklist. If you don't have time for the whole set, do these three first.

---

## 3. First, an honest question: how much do you need

The `setup` principle: **if you have fewer than about 20 documents a month that "need judgement", don't install full triage.**

Trading companies need to be careful how they count: **repeat purchase orders or PIs placed under already-approved General Terms of Sale do not count as new contracts.** What you count is: new framework agreements, distribution agreements, buyers' own purchasing terms, modified terms, and a new customer's first open-account credit.

| Mode | Suited to | Which files |
|---|---|---|
| **Light mode** | < 20 a month | `authority/matrix.md`, `authority/reserved.md`, `policies/non-lawyer-guide.md`, `policies/screening-checklist.md`, the "light process" in `policies/contract-request.md`, and `playbook/` when needed |
| **Full mode** | 20–100 a month | Everything, connected to the triage and gates of `triage` and `review` |

---

## 4. What is in this pack

```
trade-tw/en/
├── PACK.md                             ← this file
├── sources.md                          ← public-sector documents and international rules used, and where each is used
├── authority/
│   ├── authority.toml                  ← who can decide, by contract type and amount (the program reads this)
│   ├── reserved.toml                   ← on/off switches and numbers for reserved matters R1–R6, S1–S2 (the program reads this)
│   ├── escalation.toml                 ← when to check with legal and when to ask a lawyer
│   ├── matrix.md                       ← how to read the authority table, how amounts are counted, who acts as legal when there is no lawyer
│   └── reserved.md                     ← reserved matters explained item by item, with reasons
├── bu/all.md                           ← company posture (export, import, agency, triangular trade)
├── playbook/
│   ├── README.md                       ← format, the four states, the eighteen dimensions
│   ├── export-sale-sell.md             ← export and domestic sales
│   ├── import-purchase-buy.md          ← import and domestic purchasing
│   ├── oem-quality-buy.md              ← contract manufacturing, quality agreements, tooling
│   ├── distribution-appoint-sell.md    ← appointing overseas distributors and agents
│   ├── distribution-take-buy.md        ← obtaining agency rights for a foreign brand
│   ├── freight-logistics-buy.md        ← freight forwarding, customs brokerage, warehousing, insurance
│   ├── payment-lc.md                   ← payment terms and letters of credit
│   └── nda-noncircumvention.md         ← confidentiality and non-circumvention
├── policies/
│   ├── contract-request.md             ← internal review process
│   ├── contract-request-form.md        ← contract request form
│   ├── screening-checklist.md          ← export control and sanctions screening checklist
│   └── non-lawyer-guide.md             ← one-page guide for sales, purchasing and shipping staff
└── jurisdictions/TW.md                 ← Taiwan law and cross-border rules relied on (article numbers, consequences of invalidity, verification status)
```

**Numbers live in one place only.** Thresholds, approvers and the numbers for reserved matters are in the `.toml` files; `matrix.md` and `reserved.md` only explain the reasons. Where the two disagree, the `.toml` prevails.

---

## 5. How to put it into the room

1. After `setup` builds the room, it asks whether there is a suitable industry pack; if you choose this one, the whole of `trade-tw/en/` is copied into the room.
2. `setup` then asks: the four sets of thresholds for sales, purchasing, open-account credit and claim settlements, who the Legal Point Person is, and who keeps the company seals. Only then is `authority.toml` changed to `status = "configured"`; until that happens, every document is RED.
3. Hold one "adoption meeting" (section 6) and change the rows you will use from `template` to `approved`.

**Why every row is `template`:** sales staff will treat every line as something they can give away, and nobody in the company has ever really owned an imported position.

| State | Meaning | Can it support GREEN? |
|---|---|---|
| `template` | A starting point provided by this pack, with reasons under Taiwan law; the company has not yet decided whether to hold it | **No.** In triage it is treated as "no approved row" and triggers R6 |
| `proposed` | Someone said in passing "this is how we always do it"; confirm next time | No |
| `observed` | "We signed something similar before": evidence, not a decision | No |
| `approved` | Someone with authority said "sign it this way next time", recorded with job title and date | Yes |

---

## 6. The adoption meeting (about 90 minutes)

Attendees: General Manager, Sales Manager, Purchasing Manager, Finance Manager, and the shipping or operations manager.

1. **Authority table**: fill in the four sets of amount thresholds and the approver for each row (25 minutes).
2. **Reserved matters**: delete what doesn't apply and fill in the numbers in square brackets. Don't add more than two items (15 minutes).
3. **Credit limits**: list existing open-account customers and their limits, and decide who can approve new limits (15 minutes). In a trading company this step matters more than any clause.
4. **Playbook**: go through only three kinds of rows (payment, quality and claims, governing law and dispute resolution), and only in two files, `export-sale-sell.md` and `import-purchase-buy.md`, **reading the two side by side** (35 minutes). If you agree, change the row to `approved` and record the job title and date; if you're unsure, leave it as `template`.

Don't decide the other rows in the meeting. When a real contract comes in, decide them row by row at the G2 / G3 gates and write the decision back.

---

## 7. What you must fill in yourselves

Marked throughout as `[FILL: …]`. At a minimum:

- [ ] Full name of the contracting entity, Unified Business Number, chairman (legal representative)
- [ ] Whether importer/exporter registration (with the Trade Administration) is complete; main export markets and main import sources
- [ ] Company posture: `export`, `import`, `both`, `agent` (see `bu/all.md`)
- [ ] The four sets of amount thresholds and the approver's job title for each row
- [ ] Company Seal Keeper, e-signature administrator, and **who can change payee accounts at the bank**
- [ ] The numbers in square brackets in the reserved matters
- [ ] Export Screening Officer (checks the lists, collects End-Use Certificates)
- [ ] The outside counsel, customs broker, freight forwarder and insurance broker you work with
- [ ] Whether the articles of incorporation allow the company to give guarantees (Company Act (公司法) §16)

---

## 8. Limitations, stated plainly

- **This pack was written by Claude (AI). It is not legal advice and does not address any specific case.** The statutes cited are leads that have been checked against the written text, not guarantees.
- When this pack was written, the cited articles of the Foreign Trade Act, the Act Governing the Choice of Law in Civil Matters Involving Foreign Elements, the Maritime Act, the Consumer Protection Act, the Arbitration Act and the Fair Trade Act were checked against the current text in the Laws & Regulations Database of the ROC (Taiwan). **The Civil Code, the Code of Civil Procedure (民事訴訟法), the Counter-Terrorism Financing Act (資恐防制法), the Commodity Inspection Act (商品檢驗法) and the Company Act could not be reached to check against the original text**; they are marked `official_check: pending` in `jurisdictions/TW.md`. Please check them yourself before use.
- The list of CISG contracting states and each state's declared reservations change over time; this time the UNCITRAL status page could not be reached, so the related rows are marked as to be verified.
- Export control lists and sanctions lists are updated at any time. This pack only says "where to check", not what is on the lists.
- This pack does not cover: employment contracts, investment and equity documents, full consumer terms, or other countries' import rules (for example US tariffs or the EU CBAM), which are only pointed out where needed.
