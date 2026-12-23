---
translation_of: zh-TW
pack: ecommerce-tw
industry: Taiwan e-commerce brands and online retail (own website, shops on marketplaces such as Shopee and momo, social media and live-stream selling; about 5–100 people, no dedicated in-house lawyer)
language: en
jurisdiction: TW
version: 0.1.0
status: draft
written_by: Claude (AI)
verified_date: 2026-12-11
review_date: 2027-06-11
---

# Industry Template Pack: Taiwan E-commerce

This pack gives an e-commerce team with no lawyer a starting point for settling four things in a single afternoon: who can sign what, what must never be signed, where to hold the line on common contracts, and how contracts and go-live changes get sent for review.

It is not a "standard answer" to copy word for word. It is **a starting point with sources, which you are free to overturn**. Every row only counts once someone in the company with the authority to do so has confirmed it.

> This pack was drafted by AI and is not legal advice.

---

## 1. Why the e-commerce pack looks like this

Start with volume. A 20-person e-commerce brand may actually "sign" fewer than 50 contracts a year, yet every day it forms contracts with hundreds of consumers. So the weight of this pack is not on the number of contracts but on **how many times one decision gets copied**:

| Contract or rule | Roughly how often a year | How many people one mistake affects | Where it is in this pack |
|---|---|---|---|
| Website terms of sale, returns and exchanges rules, product pages | Applied hundreds of times a day; the terms change a few times a year | Every consumer | `consumer-terms-sell.md`, event rows |
| Privacy notice, membership and marketing consent | Same as above | Every member | `privacy-notice.md` |
| Marketplace seller terms (Shopee, momo, Yahoo, PChome, etc.) | Once on joining; the platforms change them a few times a year | Shop revenue | `marketplace-seller.md` |
| Payment, logistics, warehousing | A few a year | Every order | `payment-logistics-buy.md` |
| Influencers, group-buy leaders, affiliate marketing | Several a month, mostly negotiated over LINE alone | Ad audiences, regulators | `kol-affiliate.md` |
| Supplier purchasing, contract manufacturing, OEM | A dozen or so a year | Product liability | `supplier-purchase-buy.md` |
| NDAs | A few a month | Low | `nda.md` |

**Three design decisions follow from this:**

1. **The approval authority matrix has "event rows"**: changing terms, cancelling orders, launching subscriptions, promotion rules and product claims each have a fixed approver, whatever the amount. Amount thresholds do not catch this kind of risk in e-commerce.
2. **The real control point is back-office permissions**, not just the company seal and representative's seal (大小章). Who can change the returns rules, who can cancel orders in bulk, who can switch on automatic charging: the mapping table is in `bu/all.md`.
3. **Platform terms cannot be negotiated**, so in the platform playbook the point is "what to know before you accept, and when not to join", not "how to negotiate".

**The counter-argument, stated up front:** most of an e-commerce company's legal problems are not in contracts but in administrative penalties (consumer protection, the Fair Trade Commission (公平會, FTC), food and drug, tobacco and alcohol). One pack cannot solve category regulation. So this pack makes "regulated categories" reserved matter R5: a company selling food, cosmetics, health food, medical devices or alcohol should first find outside counsel or an adviser who knows that category.

---

## 2. First, an honest question: how much do you need?

| Mode | Fits | Which files |
|---|---|---|
| **Light mode** | Fewer than 20 contracts a month (most e-commerce companies) | `authority/matrix.md`, `authority/reserved.md`, `policies/non-lawyer-guide.md`, the go-live checklist in `playbook/consumer-terms-sell.md` |
| **Full mode** | 20 or more a month, or several platforms and several influencers running at once | All of them, connected to the tiers and gates of triage and review |

Light mode is not a cut-down version. The approval authority matrix, the reserved matters and the go-live checklist for the terms of sale are three documents that an e-commerce company of any size should have.

---

## 3. What is in this pack

```
ecommerce-tw/en/
├── PACK.md                              ← this file
├── authority/
│   ├── authority.toml                   ← who may decide: event rows and amount rows (code reads this)
│   ├── reserved.toml                    ← switches and numbers for reserved matters R1–R6, S1–S2 (code reads this)
│   ├── escalation.toml                  ← when to check with legal and when to ask a lawyer
│   ├── matrix.md                        ← how to read the authority matrix, how to count amounts, who acts as legal with no lawyer
│   └── reserved.md                      ← reserved matters explained, with reasons
├── bu/all.md                            ← company posture, who can sign, back-office permissions mapping
├── playbook/
│   ├── README.md                        ← format, the four states, the eighteen dimensions
│   ├── consumer-terms-sell.md           ← website terms of sale (checked against the mandatory and prohibited provisions)
│   ├── privacy-notice.md                ← privacy notice and membership marketing consent
│   ├── marketplace-seller.md            ← opening a shop on an e-commerce marketplace
│   ├── payment-logistics-buy.md         ← payment, logistics, warehousing
│   ├── kol-affiliate.md                 ← influencer sponsored posts, group-buy leaders, affiliate marketing
│   ├── supplier-purchase-buy.md         ← supplier purchasing, contract manufacturing, OEM
│   └── nda.md                           ← NDAs
├── policies/
│   ├── contract-request.md              ← review process: two tracks, contracts and go-live changes
│   ├── contract-request-form.md         ← request form
│   └── non-lawyer-guide.md              ← one-page guide for colleagues
└── jurisdictions/TW.md                  ← Taiwan legal sources, each row marked with its check status
```

**Numbers live in one place only.** Thresholds, approvers and reserved-matter numbers are in the `.toml` files; `matrix.md` and `reserved.md` only explain the reasons. Where the two differ, the `.toml` wins.

---

## 4. Which regulator-issued model provisions this pack uses

| Announcement | Issuing body and dates | Where it is used |
|---|---|---|
| Mandatory and Prohibited Provisions for Standard-Form Online Retail Contracts (零售業等網路交易定型化契約應記載及不得記載事項) | Announced by the Ministry of Economic Affairs (經濟部, MOEA) 2010-06-21, effective 2011-01-01; point 5 amended 2016-07-15, effective 2016-10-01; administered by the Ministry of Digital Affairs (數位發展部, MODA) since 2022-08-27 | Point-by-point comparison against the 14 mandatory and 8 prohibited provisions in `consumer-terms-sell.md`; reserved matter S1 |
| Guidelines on Reasonable Exceptions to the Right of Cancellation in Distance Sales (通訊交易解除權合理例外情事適用準則) | Issued by the Executive Yuan (行政院) 2015-12-31, in force 2016-01-01 | CON-EXC-01 (which goods may be excluded from the seven-day cancellation right) |
| Mandatory and Prohibited Provisions for Standard-Form Retail Gift Voucher Contracts for Goods (Services) (零售業等商品（服務）禮券定型化契約應記載及不得記載事項) | Announced by MOEA 2006-10-19 | CON-GIFT-01 (stored value, gift vouchers, electronic tickets) |
| Mandatory and Prohibited Provisions for Standard-Form Third-Party Payment Service Contracts (第三方支付服務定型化契約應記載及不得記載事項) | Announced by MOEA 2014-01-13, effective 2014-04-15; amended by MODA 2024-06-14 | PSP-LIC-01 (for reference, to judge how compliant a payment provider is) |
| Mandatory and Prohibited Provisions for Standard-Form Electronic Payment Institution Service Contracts (電子支付機構業務定型化契約應記載及不得記載事項) | Announced by the Financial Supervisory Commission (金管會, FSC) 2015-04-27; amended 2018 and 2022 | PSP-LIC-01, CON-GIFT-01 |
| Draft amendment to the online retail mandatory provisions (banning pre-set consent to auto-renewal charges) (網路交易應記載事項修正草案（禁止預設同意自動續約扣款）) | MODA, under pre-announcement 2025 to 2026 | CON-SUB-01 (follow the direction of the draft for now) |
| Regulations on Security Measures for Personal Data Files in the Digital Economy Industries (數位經濟相關產業個人資料檔案安全維護管理辦法) | Issued by MODA 2023-10-12 | PRV-SEC-01 |

**Types with no official model**: platform seller terms, logistics and warehousing (merchant side), influencer sponsored posts, supplier purchasing. These playbooks were drafted from the Civil Code (民法), the Fair Trade Act (公平交易法) and the Copyright Act (著作權法), with sources listed in each row's `law` field.

How far each announcement has been checked: see section 1 of `jurisdictions/TW.md`.

---

## 5. How it goes into a legal room

This pack is **seed data layered on top of a legal room**, not a new legal room.

1. After `setup` creates the legal room, it asks whether to apply an industry pack; if this one is chosen, it copies `ecommerce-tw/en/` over the legal room, whole.
2. `setup` then asks: the X and Y thresholds for buying and selling; who the Legal Point Person is; who holds the company seal and representative's seal (大小章) and the administrator permissions for the e-commerce back office. Only after these are answered does `authority.toml` change to `status = "configured"`; until then every contract is RED.
3. Hold one "adoption meeting" (section 6) and move the rows you want to use from `template` to `approved`.

| State | Meaning | Can it support GREEN? |
|---|---|---|
| `template` | A starting point supplied by this pack, with Taiwan-law reasons; the company has not yet decided whether to hold it | **No** |
| `proposed` | Someone said "we always do this"; to be confirmed next time | No |
| `observed` | "We have signed something like this before" — evidence, not a decision | No |
| `approved` | Someone with authority said "this is how we do it from now on", with job title and date recorded | Yes |

---

## 6. Adoption meeting (about 90 minutes)

Attendees: CEO, Head of E-commerce or Head of Operations, Head of Marketing, Head of Customer Service, Finance.

1. **Approval authority matrix**: fill in the amount thresholds and the approver for each row; map each event row to the matching back-office permission setting (30 minutes).
2. **Reserved matters**: delete those that don't apply and fill in the numbers in square brackets. For R5 you must fill in "which categories we sell" (15 minutes).
3. **Playbook**: look at only three files and a handful of rows — in `consumer-terms-sell.md`, CON-PRICE-01 (pricing error), CON-RET-01 (returns) and CON-SUB-01 (subscriptions); in `kol-affiliate.md`, KOL-CLAIM-01 and KOL-DISC-01; in `privacy-notice.md`, PRV-MKT-01. If you agree, change them to `approved` (45 minutes).

Do not try to decide the other rows all at once in the meeting. Wait until they actually come up, then decide row by row and write the decision back.

---

## 7. What you must fill in yourselves

Marked throughout with `[FILL: …]`. The minimum:

- [ ] The company's full legal name, tax ID (Unified Business Number, 統一編號) and responsible person
- [ ] Which categories you sell (this decides R5 and which claims rules apply)
- [ ] The X and Y thresholds in the approval authority matrix, and the approver's job title for each row
- [ ] Who holds the company seal and representative's seal (大小章), and who has administrator permissions for the e-commerce back office (**this is where the authority matrix is actually enforced**)
- [ ] The numbers in square brackets in the reserved matters
- [ ] Data Protection Lead (who receives breach reports, who answers access and deletion requests)
- [ ] Head of Customer Service (who is responsible for the 15-day deadline for handling consumer complaints)
- [ ] Outside counsel you work with, and the budget for `advice.engage_external`
- [ ] Whether the articles of incorporation allow the company to give guarantees (Company Act (公司法) art. 16)

> **Jurisdiction swap:** Company seals (大小章) are a Taiwan / East Asia practice; elsewhere the control point is signatory authority (board resolution, signing policy), the e-signature platform admin and, for e-commerce, the back-office admin accounts.

---

## 8. Limitations, stated plainly

- **This pack was drafted by AI and is not legal advice.** The statutes cited are leads checked on paper, not advice for any specific case. Check each against the official text before relying on it, and where `authority/matrix.md` says to get outside counsel, get it.
- At the time of writing, the Laws & Regulations Database of the Republic of China (Taiwan) (全國法規資料庫) could not be reached directly. Every row in `jurisdictions/TW.md` shows how far it has been checked; check rows marked `[VERIFY]` first.
- MODA's draft amendment on auto-renewal, the effective date of the 2025 amendment to the Personal Data Protection Act (個人資料保護法, PDPA), and the subsidiary regulations of the Personal Data Protection Commission (個資會, PDPC) are all still changing. Check these rows once a quarter.
- This pack does not cover: platform operators (where you run a platform on which others open shops), customs duties and business tax for cross-border e-commerce, full employment contracts, investment and equity documents, or applying for category licences. For imported goods, see the import/export trade pack.
