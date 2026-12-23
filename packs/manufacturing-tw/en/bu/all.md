---
translation_of: zh-TW
file: bu/all
pack: manufacturing-tw@0.1.0
bu: all
language: en
entity: "[FILL: full legal name of the company]"
tax_id: "[FILL: Unified Business Number (統一編號)]"
legal_representative_role: "Chairman of the board (company limited by shares) / director who represents the company (limited company)"
posture: "[FILL: sell | buy | both]"
cost_centre: "[FILL: optional]"
products: "[FILL: main products or processes]"
state: template
---

# Business Unit Setup: all

Starting with a single unit called `all` is normal. Split it later, once the company has a second contracting entity (for example an overseas factory or a trading subsidiary) or a second, independent plant site.

## Posture

For the same clause, the right position on the buyer's side is the exact opposite of the right position on the seller's side. Manufacturers are almost always **on both sides at once**: a seller to customers, and a buyer from raw material suppliers, processors and equipment makers. And the risk of delivery delays sits right between the two.

| Value | When to choose it | Matching playbooks in this pack |
|---|---|---|
| `sell` | You only look after the sales side (purchasing is handled by another unit or the parent company) | `customer-po-sell`, `oem-odm-sell`, `quality-warranty-sell`, `nda` |
| `buy` | You only look after the purchasing side | `materials-buy`, `outsourced-processing-buy`, `equipment-buy`, `nda` |
| `both` | You take orders yourself and do your own purchasing and outsourcing. **Most small and medium-sized manufacturers are this** | All of them |

[FILL: posture = ______]

If you choose `both`, you must do the gap table in section 4 of `policies/delay-cascade.md`, because it compares your terms on the two sides.

## Who signs for the company

Under the Company Act, a company limited by shares is represented externally by the chairman of the board (Company Act art. 208(3)); a limited company is represented by a director, and the articles of incorporation may provide for a chairman (Company Act art. 108(1)). Anyone else who signs does so under authority granted by the company.

Three things you must know:

1. **The internal authority matrix will not necessarily stop a contract from binding the company externally.** Limits on an agent's authority cannot be raised against a third party acting in good faith (Civil Code art. 107); if the company lets an employee appear to have authority to act for it, the company may be liable as if it had granted that authority (Civil Code art. 169, apparent authority).
2. **In Taiwan, authority is enforced at the moment the seal is applied.** Who keeps the company seal and the representative's seal (大小章), whether using the seal requires a request form, and who is the administrator of the e-signature platform decide who can actually sign far more than the words in the authority matrix do.
3. **Department seals (部門章) are the most common gap in a factory.** Purchasing, sales and quality assurance seals often sit in a desk drawer and get stamped on a customer's quality agreement or a supplier's long-term contract. The other side will argue that this is the company's own act (Civil Code art. 169). Write down which documents each department seal may be used on.

> **Jurisdiction swap:** Company and department seals are a Taiwan / East Asia practice, and Civil Code arts. 107 and 169 are Taiwan rules; elsewhere the control point is signatory authority (board resolution, signing policy), the e-signature platform admin, and the local rules on apparent (ostensible) authority.

[FILL: custodian of the company seal and representative's seal ______; how to request use of the seal ______]
[FILL: list of department seals, the custodian of each, and the kinds of document each may be stamped on ______]
[FILL: e-signature platform and administrator ______]

## Who is who

| Role | What they do in this pack | Fill in |
|---|---|---|
| Legal Point Person | Need not be a lawyer. Receives contract request forms, checks reserved matters, decides whether to bring in outside counsel | [FILL] |
| Safety Officer | Hazard notification and the joint coordination arrangements before outside contractors work on site (S2) | [FILL] |
| Environmental Officer | Checking the qualifications and paperwork for entrusted disposal of industrial waste (S2) | [FILL] |
| Head of Quality Assurance | First point of contact for quality agreements, customer complaints and recalls | [FILL] |
| Outside counsel | Who to contact when `escalation.toml` is triggered | [FILL] |
| Accountant | Stamp tax, tax on cross-border transactions | [FILL] |

## Other contracting entities and plant sites

[FILL: if there is an overseas factory, a trading subsidiary or a second entity, list it here and state which authority matrix applies to which entity. Transfer pricing and tax on cross-border intra-group transactions should be handled by your accountant]

*Drafted by AI. Not legal advice.*
