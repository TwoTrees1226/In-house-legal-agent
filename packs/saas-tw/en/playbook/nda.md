---
translation_of: zh-TW
file: playbook/nda
contract_type: Non-disclosure agreement (NDA)
posture: both
decision_type: nda.mutual_our_paper / nda.other
pack: saas-tw@0.1.0
language: en
---

# Playbook: Non-disclosure agreement (NDA)

**The most common mistake is not a badly drafted clause. It is "this isn't an NDA."** If the other side's NDA slips in exclusivity, an IP licence, non-solicitation, a ban on dealing with competitors, or a paragraph saying "the parties agree to develop together," it is not an NDA. It is a contract with commercial terms and must go for review under a different decision_type (see step one of `triage`).

**Every row is `state: template`.**

---

### NDA-TYPE-01 · First confirm it is an NDA
- dimension: —
- position: Contains only confidentiality obligations, exceptions, term, return, and governing law.
- fallback: —
- walk_away: Slips in exclusivity, a licence, non-solicitation, non-compete, minimum purchase, or a commitment to collaborate. → Route it to the matching decision_type; this usually triggers R2 or R3
- why: "It's just an NDA" is the document title most often signed without review.
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### NDA-DIR-01 · One-way or mutual
- dimension: CONF
- position: Mutual.
- fallback: One-way, but only when **we are purely the receiving party** (for example, the other side shows us a requirements document and we will disclose nothing).
- walk_away: We are going to disclose product or technical information but sign a one-way NDA that protects only the other side.
- why: Sales teams often show the roadmap and architecture during demos. A one-way NDA means giving those away.
- law: TW-28
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### NDA-DEF-01 · Definition of confidential information and exceptions
- dimension: CONF
- position: Information marked confidential, or information that an ordinary person would reasonably understand to be confidential by its nature. Exceptions include information that is already public, already lawfully held, independently developed, lawfully obtained from a third party, or required to be disclosed by law (with notice to the other side).
- fallback: Only marked information is protected, but oral disclosures are confirmed in writing within [FILL: 30] days.
- walk_away: No exceptions at all, or the "independently developed" exception is deleted.
- why: Without an "independently developed" exception, any feature we build ourselves could be alleged to use the other side's confidential information.
- law: TW-28
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### NDA-TERM-01 · Term
- dimension: TERM
- position: Disclosure period of 1 year; confidentiality obligation lasts until 3 years after disclosure; trade secrets stay confidential for as long as they still meet the legal requirements.
- fallback: Confidentiality obligation of 5 years.
- walk_away: All information confidential forever, with no exceptions.
- why: A permanent obligation cannot be managed, and it keeps every employee on the edge of breach forever.
- law: TW-28
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### NDA-RES-01 · Residual information (residuals)
- dimension: IP
- position: When we are the **disclosing party**, delete the residuals clause; when we are the receiving party, it is acceptable.
- fallback: Residuals do not include source code, patent information, or personal data.
- walk_away: The other side asks for a broad residuals clause while we are going to disclose our technical architecture or source code. → R2
- why: A broad residuals clause is in substance a free licence.
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### NDA-PEN-01 · Liquidated damages
- dimension: REF
- position: No liquidated damages; claim actual losses and the right to seek an injunction.
- fallback: Liquidated damages of [FILL: NT$ ____], applying equally to both sides.
- walk_away: High liquidated damages that only we bear. → R1
- why: A court can reduce excessive liquidated damages (TW-04), but one-sided high liquidated damages are, in negotiation, a signal of imbalance.
- law: TW-04
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Taiwan courts reduce excessive liquidated damages (Civil Code (民法) art. 250/252); under the common-law penalty doctrine the clause can be struck entirely (UK Cavendish v Makdessi; US reasonable pre-estimate). Look up the local rule on liquidated damages and penalties.

### NDA-RET-01 · Return and destruction
- dimension: TERM
- position: Return or destroy on request; anything kept because the law requires it or because of internal backup systems remains subject to the confidentiality obligation.
- fallback: Provide a certificate of destruction.
- walk_away: Must be deleted immediately from all backups.
- why: A promise you cannot keep is a guaranteed breach.
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### NDA-LAW-01 · Governing law and jurisdiction
- dimension: LAW
- position: Laws of the Republic of China (Taiwan); Taiwan Taipei District Court.
- fallback: The Taiwan court where the other side is located.
- walk_away: Foreign law and a foreign court. → R4
- why: Same as `SUB-LAW-01`.
- law: TW-21 · TW-22
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

> **Jurisdiction swap:** Replace Taiwan law and the Taipei District Court with your home law and court. Look up the local choice-of-law and forum rules (EU Rome I); note that Taiwan is not a party to the New York Convention.

---

## Minimum standard: NDAs you can sign yourself

If all of the following are met, it is `nda.mutual_our_paper` and any manager may sign:
- It uses the company NDA template, **with not a single word changed**;
- It is mutual;
- The other side is a company, not an individual;
- There are no attachments and no description of collaboration or development.

If any one of these is not met, send it to the Legal Point Person.
