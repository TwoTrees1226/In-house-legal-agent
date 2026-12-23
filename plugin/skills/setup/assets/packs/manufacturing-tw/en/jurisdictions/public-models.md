---
translation_of: zh-TW
file: public-models
pack: manufacturing-tw
language: en
written_by: Claude (AI)
verified_date: 2026-12-11
review_date: 2027-06-11
note: >
  The government model contracts, templates and guidance this pack draws on. Each item
  lists the issuing agency, the date, what we actually read, and where it is used in this
  pack. Items marked "full text not read" were used only by their title, date or a
  second-hand excerpt; check them yourself first.
---

# Model contracts and government guidance we refer to

## The short version

**Taiwan has no "model manufacturing contract" for small and mid-sized manufacturers.** The Ministry of Economic Affairs has not published sale, contract manufacturing or subcontract processing templates for small and mid-sized enterprises (none found at the time of writing); the Intellectual Property Office, MOEA (TIPO) has not published an official NDA template either; what it publishes is a trade secret protection handbook and checklist. The Department of Consumer Protection, Executive Yuan's "mandatory and prohibited provisions for standard form contracts" (定型化契約應記載及不得記載事項) are for business-to-consumer (B2C) contracts and don't apply to dealings between manufacturers.

So this pack uses government models **as a benchmark**, not as text to copy:

- **The PCC's procurement model contracts** are the most widely cited and most complete "buyer-side" contracts in Taiwan, especially on late-delivery liquidated damages, acceptance, warranty and price adjustment. The terms customers put forward (especially customers with a public-sector background) often come straight from them. If you know the numbers in the model, you know whether the other side's demands go beyond the norm.
- **Documents from the Ministry of Labor, the Occupational Safety and Health Administration, the Ministry of Environment, TIPO, the Fair Trade Commission and the Ministry of Finance** are practical guides to the duties the law places directly on a factory. Contracts have to be written to fit these duties; otherwise, however good the contract, the responsibility still sits with you.

---

## 1. Procurement and trading terms (as a benchmark)

### PCC-01 · Model Contract for Procurement of Property (財物採購契約範本)
- Issued by: Public Construction Commission, Executive Yuan (PCC)
- Date: 1141230 (version of 2025-12-30, ROC year 114)
- What we read: the full text of the latest version could not be read at the time of writing. Article numbers and figures come from the version forwarded by the Taipei City Government on 109-02-24 (2020-02-24): art. 14, late-delivery liquidated damages default to 1‰ per day, capped at 20% of the total contract price; art. 12, a 30-day acceptance period; art. 13, the warranty period is filled in by the agency; art. 5, adjustment when the price index moves by more than 5%; art. 15, the damages cap excludes intent and gross negligence.
- Used in this pack: `policies/delay-cascade.md` Tool 3 (liquidated damages benchmark), `playbook/customer-po-sell.md` CPO-REF-01, CPO-PRICE-01, `playbook/equipment-buy.md` EQP-REF-01, EQP-SLA-02.
- Status: **full text of the latest version not read**. Before use, download the 1141230 version from the PCC website and check the article numbers and figures.

### PCC-02 · Key Points for Procurement Contracts (採購契約要項)
- Issued by: Public Construction Commission, Executive Yuan (PCC)
- Date: amended 108-08-06 (2019-08-06)
- What we read: point 45, the cap on late-delivery liquidated damages (20% of the total contract price); points 46 and 49, force majeure and extensions; point 39, price adjustment; point 58, the damages cap; point 24, contract changes must be in writing; point 66, compensation.
- Used in this pack: `policies/delay-cascade.md`, `playbook/customer-po-sell.md` (CPO-REF-01, CPO-FM-01, CPO-LIA-01).
- Status: read and checked against the points above.

### PCC-03 · Model Contract for Procurement of Services (勞務採購契約範本), Model Contract for Procurement of Construction (工程採購契約範本)
- Issued by: Public Construction Commission, Executive Yuan (PCC)
- Date: services 1141231 (2025-12-31), construction 1141230
- What we read: only the version dates were confirmed; the full text was not read.
- Used in this pack: mentioned only in `playbook/equipment-buy.md`, where it explains that "when equipment includes installation, the customer may apply the construction model".
- Status: **full text not read**.

## 2. Labour and occupational safety

### MOL-01 · Guidelines for Determining Employment Contracts (勞動契約認定指導原則)
- Issued by: Ministry of Labor
- Date: 108-11-19 (2019-11-19)
- What we read: how personal, economic and organisational subordination are assessed, and the 25-item checklist.
- Used in this pack: `playbook/outsourced-processing-buy.md` OUT-EMP-01 (whether individual contractors and piece-rate workers are really employees), `jurisdictions/TW.md` TW-12.
- Status: read.

### OSHA-01 · Technical Guidelines for Contractor Management (承攬管理技術指引); 2025 (ROC year 114) amendment to the Occupational Safety and Health Act
- Issued by: Occupational Safety and Health Administration, Ministry of Labor
- Date: technical guidelines 104-12-14 (2015-12-14); Occupational Safety and Health Act amendment promulgated 114-12-19 (2025-12-19), effective 115-07-01 (2026-07-01)
- What we read: the technical guidelines' process for advance hazard briefings, coordination organisations and entry control; the new text of §25–§27 of the Occupational Safety and Health Act and the new §27-1.
- Used in this pack: `playbook/equipment-buy.md` EQP-EMP-01, `policies/non-lawyer-guide.md`, `authority/reserved.md` S2, `jurisdictions/TW.md` TW-331.
- Status: **the technical guidelines predate the 2025 amendment**, so parts of the process may no longer be sufficient; the latest amended version of the Occupational Safety and Health Administration's "Points for Inspecting Contractor Management" (承攬管理檢查注意事項) was not found. Supplement them with the new law and the Administration's latest documents.

## 3. Environment

### MOENV-01 · Rules for Determining the Duty of Due Care in Entrusted Waste Clearance by Businesses (事業委託清理之相當注意義務認定準則)
- Issued by: Ministry of Environment (formerly the Environmental Protection Administration, Executive Yuan)
- Date: amended 110-02-23 (2021-02-23)
- What we read: art. 2 (confirm the entrusted party's qualifications before entrusting, what the entrustment contract must state, and requiring the entrusted party to provide proof of proper clearance).
- Used in this pack: `authority/reserved.md` S2, `buy.waste` in `authority/authority.toml`, `jurisdictions/TW.md` TW-334.
- Status: read. The parent law, the Waste Disposal Act, was amended on 115-07-15 (2026-07-15); we did not find whether the rules' article numbers changed with it.

## 4. Trade secrets

### TIPO-01 · Trade Secret Protection Practical Handbook 3.0 (營業秘密保護實務教戰手冊 3.0)
- Issued by: Intellectual Property Office, MOEA (TIPO)
- Date: August 2022 (ROC year 111)
- What we read: practical ways to take reasonable confidentiality measures (classification, marking, access control, signing a confidentiality agreement before external disclosure). The handbook **does not include an official NDA template**.
- Used in this pack: `playbook/nda.md`, `playbook/outsourced-processing-buy.md` OUT-CONF-01.
- Status: read.

### TIPO-02 · Trade Secret Protection Checklist for Small and Medium Enterprises (中小企業營業秘密保護機制檢核表)
- Issued by: Intellectual Property Office, MOEA (TIPO)
- Date: 110-06-08 (2021-06-08)
- What we read: self-check items for small and mid-sized enterprises.
- Used in this pack: `playbook/nda.md`, `policies/non-lawyer-guide.md`.
- Status: read.

## 5. Bargaining position with large customers

### FTC-01 · Fair Trade Commission Principles for Handling Cases under Article 25 of the Fair Trade Act (公平交易委員會對於公平交易法第二十五條案件之處理原則)
- Issued by: Fair Trade Commission
- Date: amended 106-01-13 (2017-01-13)
- What we read: point 7(4), dependency and abuse of relative market advantage.
- Used in this pack: `playbook/customer-po-sell.md` CPO-PAY-02 (unilateral deductions), `jurisdictions/TW.md` TW-337.
- Status: read.

### FTC-02 · Fair Trade Commission Guidelines on Trading Practices of Distribution Businesses (公平交易委員會對於流通事業交易行為規範說明)
- Issued by: Fair Trade Commission
- Date: amended 104-12-29 (2015-12-29)
- What we read: point 10(1) and (2), the forms of charging suppliers additional fees and making unilateral deductions. This document is for the retail and distribution sector; manufacturers can only use it **by analogy**.
- Used in this pack: `playbook/customer-po-sell.md` CPO-PAY-02.
- Status: read.

## 6. Tax

### MOF-01 · Stamp Tax Savings Handbook (印花稅節稅手冊) (tax portal)
- Issued by: Ministry of Finance
- Date: updated 115-08-26 (2026-08-26)
- What we read: the explanation of 1‰ on contracts for work and NT$12 per contract for the sale of movable property; an example of signing separate contracts for equipment sale and installation. We also found Ministry of Finance order 台財稅字第10404573930號 (Tai-Cai-Shui order No. 10404573930) of 104-07-09 (2015-07-09), which treats government procurement e-contracts signed with electronic signatures as documents still to be taxed or exempted under the law.
- Used in this pack: `playbook/outsourced-processing-buy.md` OUT-PAY-01, `playbook/equipment-buy.md`, `jurisdictions/TW.md` TW-20.
- Status: read. **No general Ministry of Finance ruling was found on whether electronic contracts in general are exempt from stamp tax**; have an accountant confirm.

## 7. Mentioned only for explanation, not used in this pack

### CPC-01 · B2C mandatory and prohibited provisions for standard form contracts published by the Department of Consumer Protection, Executive Yuan
- Examples: Mandatory and Prohibited Provisions for Standard Form Contracts for Online Transactions in Retail and Other Sectors (零售業等網路交易定型化契約應記載及不得記載事項) (published 99-06-21 (2010-06-21), point 5 amended 105-07-15 (2016-07-15); competent authority since 111-08-27 (2022-08-27) is the Ministry of Digital Affairs); Gift Vouchers for Goods (Services) (商品（服務）禮券) (published 109-04-10 (2020-04-10), effective 110-01-01 (2021-01-01)).
- Why not used: these are rules for business-to-consumer dealings. They don't apply to dealings between manufacturers; only when you sell directly to consumers yourself do you need to look at the relevant provisions (the e-commerce template pack covers this).
- Status: only the names and dates were confirmed.

---

## What we didn't find

- Sale, contract manufacturing or subcontract processing contract templates for manufacturers published by the Small and Medium Enterprise and Startup Administration, MOEA (經濟部中小及新創企業署)
- An official NDA template published by TIPO
- The latest amendment date of the Occupational Safety and Health Administration's "Points for Inspecting Contractor Management"

If you know of any of these documents, add them here and change the `source` of the related playbook rows to point to them.

*Drafted by AI. Not legal advice.*
