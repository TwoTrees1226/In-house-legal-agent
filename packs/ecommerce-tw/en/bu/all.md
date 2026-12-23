---
translation_of: zh-TW
bu: all
pack: ecommerce-tw@0.1.0
language: en
entity: "[FILL: full legal name of the company]"
tax_id: "[FILL: tax ID (Unified Business Number, 統一編號)]"
legal_representative_role: "Chairman of the board (company limited by shares) / director who represents the company (limited company)"
posture: "[FILL: sell | both]"
channels: "[FILL: own website, platform names]"
categories_sold: "[FILL: e.g. clothing, homeware, food]"
state: template
written_by: Claude (AI)
---

# Business Unit Setup: all

Starting with a single unit called `all` is normal. Split it later, once the company has a second contracting entity (for example an overseas subsidiary or a separate brand company).

## Posture

Almost every e-commerce company is `both`: a seller to consumers, and a buyer or the regulated party towards platforms, payment, logistics, suppliers and influencers.

| Value | When to choose it | Matching playbooks |
|---|---|---|
| `sell` | Own website only, you buy your own stock, and you sign almost no purchasing contracts (rare) | `consumer-terms-sell`, `privacy-notice`, `nda` |
| `both` | Own website plus platforms, with suppliers and influencer partnerships — **most e-commerce companies** | All of them |
| `platform` | What you run is a platform on which others open shops | **Not covered by this pack**; platform operators have their own obligations |

[FILL: posture = ______]

## Who signs for the company

Under the Company Act (公司法), a company limited by shares is represented externally by the chairman of the board (Company Act art. 208(3)); a limited company is represented by a director (Company Act art. 108(1)). Anyone else who signs does so under authority granted by the company.

## The real enforcement point in e-commerce: back-office permissions

At a software company, authority sits with "who can get hold of the company seal and representative's seal (大小章)". E-commerce adds a place that is overlooked even more often: **who can change things in the back office**.

| Back-office action | Matching decision_type | Who has permission |
|---|---|---|
| Edit the terms page, returns and exchanges page, privacy page | `consumer.terms_change` | [FILL] |
| Edit product page text (regulated categories) | `consumer.claims_copy` | [FILL] |
| Set up coupons, promotions, prize draws | `consumer.campaign` | [FILL] |
| Cancel orders in bulk | `consumer.order_cancel` | [FILL] |
| Click to accept new terms in the platform's seller centre | `platform.join` | [FILL] |
| Change the payment set-up or payout account | `buy.payment` | [FILL] |
| Export member or order data | R2, `legal.respond` | [FILL] |

The internal authority matrix cannot stop a contract from binding the company externally: limits on an agent's authority cannot be raised against a third party acting in good faith (Civil Code (民法) art. 107), and if the company lets someone appear to have authority to act for it, the company is liable as if it had granted that authority (Civil Code art. 169). So the authority matrix is internal discipline; **the real gates are back-office account permissions, the company seal and representative's seal, and e-signature accounts**.

> **Jurisdiction swap:** Company seals (大小章) are a Taiwan / East Asia practice; elsewhere the control point is signatory authority (board resolution, signing policy), the e-signature platform admin and the back-office admin accounts. Civil Code arts. 107 and 169 are Taiwan rules; in common-law countries the analogue is apparent (ostensible) authority.

[FILL: seal custodian ______; how to request use of the seal ______]
[FILL: shop platform back-office administrator ______; holder of the main account in the platform seller centre ______]

## Other contracting entities

[FILL: if there is an overseas subsidiary or a second brand company, list it here and state which authority matrix applies to each]
