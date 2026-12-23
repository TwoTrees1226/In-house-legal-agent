---
translation_of: zh-TW
bu: all
language: en
entity: "[FILL: full legal name of the company]"
tax_id: "[FILL: Unified Business Number (統一編號)]"
legal_representative_role: "Chairman of the board (company limited by shares) / director who represents the company (limited company)"
posture: "[FILL: sell | both]"
cost_centre: "[FILL: optional]"
products: "[FILL: product names]"
state: template
---

# Business Unit Setup: all

Starting with a single unit called `all` is normal. Split it later, once the company has a second contracting entity (for example an overseas subsidiary) or a second product line with its own budget.

## Posture

Posture is the single most important field in the whole room: for the same clause, the right position on the buyer's side is the exact opposite of the right position on the seller's side.

| Value | When to choose it | Matching playbooks in this pack |
|---|---|---|
| `sell` | You mainly sell your own SaaS to business customers | `saas-subscription-sell`, `customer-paper-sell`, `dpa-processor`, `nda` |
| `buy` | Purchasing only (rare for a SaaS company itself) | `vendor-saas-buy`, `contractor-dev-buy`, `nda` |
| `resell` | You act as an agent or distributor for someone else's product | Not covered by this pack; planned for the next version |
| `both` | You sell a product and also buy a lot of cloud and outsourcing — **this is actually what most SaaS companies are** | All of them |

[FILL: posture = ______]

## Who signs for the company

Under the Company Act (公司法), a company limited by shares is represented externally by the chairman of the board (Company Act art. 208(3)); a limited company is represented by a director (Company Act art. 108(1)). Anyone else who signs does so under authority granted by the company.

Two things you must know:

1. **The internal authority matrix will not necessarily stop a contract from binding the company externally.** Limits on an agent's authority cannot be raised against a third party acting in good faith (Civil Code (民法) art. 107); if the company lets an employee appear to have authority to act for it, the company may be liable as if it had granted that authority (Civil Code art. 169, apparent authority). The authority matrix is internal discipline. **The real gate is the company seal and the e-signature accounts.**

> **Jurisdiction swap:** Civil Code arts. 107 and 169 are Taiwan rules; in common-law countries the analogue is apparent (ostensible) authority.

2. **In Taiwan, authority is enforced at the moment the seal is applied.** Who keeps the company seal and the representative's seal (大小章, the company's registered seal and the legal representative's seal), whether using the seal requires a request form, and who is the administrator of the e-signature platform — these decide who can actually sign far more than the words in the authority matrix do.

> **Jurisdiction swap:** Company seals (大小章) are a Taiwan / East Asia practice; elsewhere the control point is signatory authority (board resolution, signing policy) and the e-signature platform admin.

[FILL: seal custodian ______; how to request use of the seal ______]
[FILL: e-signature platform and administrator ______]

## Other contracting entities

[FILL: if there is an overseas subsidiary or a second entity, list it here and state which authority matrix applies to which entity]
