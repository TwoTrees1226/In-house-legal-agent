---
translation_of: zh-TW
file: playbook/nda
contract_type: Non-disclosure agreement (NDA)
posture: both
decision_type: nda.mutual_our_paper / nda.other
pack: ecommerce-tw@0.1.0
language: en
written_by: Claude (AI)
---

# Playbook: Non-disclosure agreement

The most common occasions for an e-commerce business to sign an NDA: talking to a brand about distribution or a co-branded line, talking to a contract manufacturer about a new product, and talking to investors or acquirers about operating data. **The most common mistake is not a badly drafted clause. It is "this isn't an NDA at all"**: if the other side's version slips in exclusivity, a licence, a ban on dealing with other suppliers, or a ban on developing products ourselves, it is a contract with commercial terms and must go under a different decision_type.

**Every row is `state: template`.**

---

### NDA-TYPE-01 · First confirm it is an NDA
- dimension: —
- position: Contains only confidentiality obligations, exceptions, term, return, and governing law.
- fallback: —
- walk_away: Slips in exclusivity, a licence, non-solicitation, non-compete, minimum purchase, or a commitment to collaborate. → Route it to the matching decision_type; this usually triggers R2 or R3
- why: "It's just an NDA" is the document most often signed without review.
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### NDA-DIR-01 · One-way or mutual
- dimension: CONF
- position: Mutual.
- fallback: Accept one-way only when we are purely the receiving party.
- walk_away: We are going to disclose sales data, member profiles or supplier prices, but sign a one-way NDA that protects only the other side.
- why: An e-commerce business's most valuable secrets are its sales data and purchase costs.
- law: EC-46
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### NDA-PD-01 · Personal data stays out of the NDA
- dimension: COMP
- position: Do not exchange member or order data that identifies individuals under an NDA; where needed, use aggregated or de-identified data instead.
- fallback: —
- walk_away: Handing over a member list on the strength of an NDA. → R2
- why: An NDA is not a lawful basis under the Personal Data Protection Act (個人資料保護法, PDPA) for providing data to a third party (EC-20).
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### NDA-TERM-01 · Term
- dimension: TERM
- position: Disclosure period of 1 year; confidentiality obligation lasts until 3 years after disclosure; trade secrets stay confidential for as long as they still meet the legal requirements.
- fallback: Confidentiality obligation of 5 years.
- walk_away: All information confidential forever, with no exceptions.
- why: A permanent obligation cannot be managed.
- law: EC-46
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### NDA-PEN-01 · Liquidated damages
- dimension: REF
- position: No liquidated damages; claim actual losses and the right to seek an injunction.
- fallback: Liquidated damages of [FILL: NT$ ____], applying equally to both sides.
- walk_away: High liquidated damages that only we bear. → R1
- why: A court can reduce excessive liquidated damages, but one-sided high liquidated damages are in themselves a signal of imbalance (EC-40).
- law: EC-40
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### NDA-LAW-01 · Governing law and jurisdiction
- dimension: LAW
- position: Laws of the Republic of China (Taiwan); [FILL: company location] District Court.
- fallback: The Taiwan court where the other side is located.
- walk_away: Foreign law and a foreign court. → R4
- why: Where a dispute is heard decides whether the clauses are of any use.
- law: EC-45
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

---

## NDAs you can sign yourself

If all of the following are met, it is `nda.mutual_our_paper` and Any Manager may sign:
- It uses the company template, **with not a single word changed**;
- It is mutual;
- The other side is a company, not an individual;
- There are no attachments and no description of collaboration or development;
- No personal data is exchanged.

If any one of these is not met, send it to the Legal Point Person.
