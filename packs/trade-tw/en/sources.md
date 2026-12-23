---
translation_of: zh-TW
file: sources
pack: trade-tw@0.1.0
language: en
written_by: Claude (AI)
verified_date: 2026-12-11
---

# Sources: which public-sector documents and international rules were used

This page answers two questions: **which published documents this pack drew on**, and **which row of which file each one is used in**. Dates are given as marked on the documents, in either the ROC (Minguo) or the Western calendar.

---

## 1. Model contracts published by the Executive Yuan and its ministries

| Document | Issued by | Date | Where it is used | Conclusion |
|---|---|---|---|---|
| Catalogue of standard-form contract templates (96 in total) | Compiled by the Department of Consumer Protection, Executive Yuan; each template set by the competent authority for its sector | Catalogue read on 2026-12-11; the newest template is dated 115-11-06 | Section 1 of `PACK.md` | **All of them are consumer contracts; there is no B2B trade template.** Not used as a source for this pack's clauses |
| Standard-form contract template for the sale of electrical appliances | Ministry of Economic Affairs (published by the Department of Consumer Protection, Executive Yuan) | 85-06-29 | IMP-CON-01 in `import-purchase-buy.md` | Only relevant when an importer sells home appliances directly to consumers; its warranty and return/exchange terms are the baseline consumers will expect, and the importer should confirm that its upstream supplier can back them |
| Procurement of Goods model contract | Public Construction Commission (PCC) | Listed as 95-10-18 on the PCC's "tender documents and forms" page; **this date looks too old, so check the latest version on the Government e-Procurement System before use** | R5 in `reserved.md`; EXP-GOV-01 in `export-sale-sell.md` | When selling to government agencies or state-owned enterprises, the other side will use this template, and it usually can't be negotiated. This pack's approach is to "understand what it adds beyond our terms", not to change it |

## 2. Guidance documents from the authorities (not model contracts, but they shape how clauses are written)

| Document | Issued by | Date | Where it is used |
|---|---|---|---|
| Common international trade dispute cases (slide deck) | International Trade Administration, Ministry of Economic Affairs (formerly Bureau of Foreign Trade) | Undated | Dispute types in section 2 of `PACK.md`; EXP-DISP-01 in `export-sale-sell.md`; dispute handling in `policies/contract-request.md` |
| Rules and practice for the import and export of Strategic High-Tech Commodities (SHTC) (slide deck) | Bureau of Foreign Trade, Ministry of Economic Affairs | 2018-11-20 | Red flag warnings and the End-Use Certificate in `policies/screening-checklist.md`; reserved matter S1 |
| Lists of Strategic High-Tech Commodities, specified Strategic High-Tech Commodities and export-controlled areas; Dual-use items and technology export control list; Common military list; Sensitive commodities list for exports to Iran and North Korea; High-tech commodities list for exports to Russia and Belarus; SHTC export entity list | Ministry of Economic Affairs (administered by the International Trade Administration) | Updated at any time; in November 2025 the Ministry of Economic Affairs gave advance notice of 18 new controlled items (per a Central News Agency report of 2025-11-17) | `policies/screening-checklist.md`; S1. **This pack does not reproduce the lists, only where to check them** |
| Trade Secret Protection Practical Handbook 3.0 | Taiwan Intellectual Property Office (TIPO) | August 111 edition (web page updated 114-04-17) | NDA-MEAS-01 in `nda-noncircumvention.md` |
| Reasonable confidentiality measures procedure for small and medium enterprises | Taiwan Intellectual Property Office (TIPO) website | Undated | As above |

## 3. International rules in common use (private bodies or conventions, not Taiwan government publications)

| Rule | Made by | Where it is used | Note |
|---|---|---|---|
| United Nations Convention on Contracts for the International Sale of Goods (CISG, 1980) | United Nations Commission on International Trade Law (UNCITRAL) | LAW rows in `export-sale-sell.md` and `import-purchase-buy.md`; TW-115 to TW-117 in `jurisdictions/TW.md` | **Taiwan is not a contracting state, but the CISG may still apply to your contracts**; see TW-115 |
| Incoterms® 2020 | International Chamber of Commerce (ICC) | EXP-INCO-01 in `export-sale-sell.md`; IMP-INCO-01 in `import-purchase-buy.md`; `freight-logistics-buy.md` | Deals only with the place of delivery, transfer of risk, allocation of costs and customs clearance obligations; **does not deal with transfer of ownership, payment or liability for breach** |
| Uniform Customs and Practice for Documentary Credits (UCP 600) | International Chamber of Commerce (ICC) | `payment-lc.md` | Banks examine only documents, not goods (UCP 600 §5); if the documents don't comply, payment can be refused |

## 4. Statutes

Statutory provisions, their verification status and what happens when they are not met are all in `jurisdictions/TW.md`. This time the following were checked against the Laws & Regulations Database of the ROC (Taiwan): the Foreign Trade Act (貿易法), the Act Governing the Choice of Law in Civil Matters Involving Foreign Elements (涉外民事法律適用法), the Maritime Act (海商法), the Consumer Protection Act (消費者保護法), the Arbitration Act (仲裁法) and the Fair Trade Act (公平交易法). Not yet checked: the Civil Code (民法), the Code of Civil Procedure (民事訴訟法), the Counter-Terrorism Financing Act (資恐防制法), the Commodity Inspection Act (商品檢驗法) and the Company Act (公司法).

---

*Drafted by AI. Not legal advice.*
