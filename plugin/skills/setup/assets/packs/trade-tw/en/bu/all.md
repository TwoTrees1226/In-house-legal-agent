---
translation_of: zh-TW
file: bu/all
pack: trade-tw@0.1.0
bu: all
language: en
entity: "[FILL: full company name]"
tax_id: "[FILL: Unified Business Number]"
importer_exporter_registration: "[FILL: whether importer/exporter registration is complete]"
legal_representative_role: "Chairman (company limited by shares) / director who represents the company (limited company)"
posture: "[FILL: export | import | both | agent]"
main_markets: "[FILL: main export markets]"
main_sources: "[FILL: main import or sourcing regions]"
state: template
---

# Business Unit Setup: all

Starting with a single unit called `all` is normal. Split it later, once the company has a second contracting entity (for example an offshore company in Hong Kong or Singapore).

## Posture

Posture is the single most important field in the whole room: for the same clause, the right position for a buyer is exactly the opposite of the right position for a seller. Trading companies often **stand on both sides of the same shipment**: buying from the factory and selling to the overseas customer.

| Value | When to choose it | Matching playbooks |
|---|---|---|
| `export` | You mainly sell goods from Taiwan or elsewhere to overseas buyers | `export-sale-sell`, `payment-lc`, `freight-logistics-buy`, `distribution-appoint-sell`, `nda-noncircumvention` |
| `import` | You mainly import foreign goods to sell in Taiwan | `import-purchase-buy`, `oem-quality-buy`, `payment-lc`, `freight-logistics-buy`, `nda-noncircumvention` |
| `agent` | You mainly act as agent or distributor for foreign brands | `distribution-take-buy`, `import-purchase-buy`, `payment-lc` |
| `both` | You buy and sell, or do triangular trade: **most trading companies are actually this** | All |

[FILL: posture = ______]

## Triangular trade and offshore companies

If you use an offshore company (for example in Hong Kong, Singapore or Samoa) to take orders while the Taiwan company ships, or the Taiwan company takes orders and a factory in a third country ships directly to the buyer:

1. **Every contract must state clearly which entity signed it.** The buyer sues the entity named in the contract, not the "group" you have in mind.
2. **Back-to-back terms must line up entity by entity.** If the offshore company promises the buyer a two-year warranty and the Taiwan company only gets one year from the factory, who carries the year in between must be written into the corresponding intercompany agreement.
3. Tax and transfer pricing are outside the scope of this pack; please consult an accountant separately.

[FILL: other contracting entities ______, and which authority table applies to each]

## Who signs for the company

Under the Company Act (公司法), a company limited by shares is represented externally by its chairman (Company Act §208 III); a limited company is represented by a director (Company Act §108 I). Anyone else who signs does so on the company's authorisation.

Two things you must know:

1. **The internal authority table does not necessarily limit what binds the company externally.** Limits on an agent's authority cannot be raised against a third party acting in good faith (Civil Code (民法) §107); if the company lets an employee appear to have authority, it may be liable as the principal (Civil Code §169, apparent authority). The authority table is internal discipline. **The real gates are the company seals, the e-signature accounts and online banking permissions.**
2. **For a trading company, the third gate is the bank.** Who can add a payee, change a payee account or release a transfer in online banking decides more directly than who can use the seals whether money goes out. At a minimum, make sure "adding a payee" and "releasing a transfer" are not done by the same person.

[FILL: Company Seal Keeper ______; how to request use of the seals ______]
[FILL: e-signature platform and administrator ______]
[FILL: online banking: adds payees ______; releases transfers ______]

---

*Drafted by AI. Not legal advice.*
