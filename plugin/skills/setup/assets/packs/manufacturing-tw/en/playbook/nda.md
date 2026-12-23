---
translation_of: zh-TW
file: playbook/nda
contract_type: Confidentiality agreement (drawings, samples, processes)
posture: mutual
decision_type: nda.mutual_our_paper / nda.other
pack: manufacturing-tw@0.1.0
language: en
written_by: Claude (AI)
---

# Playbook: confidentiality agreement (mutual)

**When to use:** A customer asking for a quote wants to give you drawings; you want to give drawings to a processor for a quote; a supplier is coming to see your production line; two companies are discussing joint development.

**The biggest difference between a manufacturing NDA and a software NDA:** What needs protecting is **physical** (samples, moulds/tooling, jigs and fixtures) and **visible** (processes seen during a plant visit). So the NDA must say "no reverse engineering" and "no photos during visits"; just saying "do not disclose information" is not enough.

**Why an NDA matters to you:** For a trade secret to be protected by law, it must be information for which the owner "has taken reasonable confidentiality measures" (Trade Secrets Act art. 2, TW-28). If you hand over drawings without signing an NDA, it becomes very hard to claim later that they are trade secrets. The Ministry of Economic Affairs' Intellectual Property Office (TIPO) handbook recommends signing confidentiality agreements with outsourced vendors and defining the confidentiality period and scope as far as possible (public model TIPO-01), but **TIPO has not published an official NDA template**; the positions in these rows are organised from the handbook's main points.

**Every row is `state: template`.**

---

### NDA-CONF-01 · Scope of confidential information
- dimension: confidentiality (CONF)
- position: Technical and business information disclosed in writing, electronically or orally, including drawings, specifications, BOMs, process parameters, samples, moulds/tooling, jigs and fixtures, and everything seen during visits to the plant; written information is marked "Confidential", and information disclosed orally or during visits is confirmed in writing within [FILL: 15] days.
- fallback: Only information marked "Confidential" is protected, but samples and processes seen during visits always count as confidential.
- walk_away: Only marked written information is protected; visits and samples are not.
- why: In manufacturing, leaks happen most easily through visits and samples, not documents.
- law: TW-28
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### NDA-CONF-02 · No reverse engineering
- dimension: CONF · IP
- position: The receiving party may not take apart, measure, analyse or reverse engineer samples, parts or moulds/tooling, and may not apply for patents based on the confidential information.
- fallback: Non-destructive testing of appearance and function is allowed for the purpose of deciding whether to buy.
- walk_away: The other side wants to keep the right to reverse engineer.
- why: Once a sample has been taken apart and measured, your design is in the other side's hands.
- law: TW-28
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### NDA-CONF-03 · Confidentiality period
- dimension: CONF · termination (TERM)
- position: General information kept confidential for [FILL: 5] years; trade secrets such as processes and formulations kept confidential for as long as they remain trade secrets.
- fallback: General information 3 years; trade secrets [FILL: 10] years.
- walk_away: A confidentiality period of 1 year or less, with no separate treatment for trade secrets.
- why: TIPO's handbook recommends setting a confidentiality period for specific information wherever possible, or agreeing that it lasts until the information is no longer secret (public model TIPO-01). A process usually stays valuable longer than general business information.
- law: TW-28 · public model: TIPO-01
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### NDA-CONF-04 · Residual information clause (residuals)
- dimension: CONF
- position: Not accepted.
- fallback: Limited to general skills and experience, expressly excluding drawings, numerical values, formulations and process parameters.
- walk_away: Information "retained in the memory" of the receiving party's staff may be used freely.
- why: A residuals clause lets the other side's engineers lawfully walk away with everything they have seen.
- law: TW-28
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### NDA-CONF-05 · Return and destruction
- dimension: CONF
- position: At the disclosing party's request or when the contract ends, the receiving party returns or destroys all confidential information, samples and copies within [FILL: 10] working days, and gives a written certificate.
- fallback: Backups that must be kept by law may be kept, but remain subject to the confidentiality obligation.
- walk_away: No duty to return.
- why: Without a duty to return, the material is still in the other side's hands when the confidentiality period ends.
- law: —
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### NDA-REF-01 · Penalty
- dimension: refunds, clawbacks, penalties (REF)
- position: For a breach of confidentiality, a penalty of NT$ [FILL: ____], without affecting the disclosing party's right to claim other damages.
- fallback: The penalty serves as a pre-agreed total of damages.
- walk_away: We are the receiving party, and the penalty the other side asks for is more than [FILL: 10] times what we stand to gain from this collaboration. → R1
- why: Damage to a trade secret is hard to prove; an agreed penalty saves you from having to prove it, but if it is excessive a court can reduce it (Civil Code art. 252). For intentional infringement, a court can award up to three times the damage (Trade Secrets Act art. 13(2)).
- law: TW-309 · TW-28
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### NDA-ETH-01 · Non-solicitation
- dimension: morality and restrictions (ETH)
- position: Not put in the NDA.
- fallback: Mutual, limited to staff directly involved in this project, for 12 months.
- walk_away: One-way, or a ban on hiring "any" of the other side's employees for more than 12 months. → R3
- why: The purpose of an NDA is confidentiality, not limiting the movement of talent.
- law: —
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### NDA-LAW-01 · Governing law and jurisdiction
- dimension: governing law (LAW)
- position: Laws of the Republic of China (Taiwan); the [FILL: where we are located] District Court as the court of first instance. (Intellectual property cases may by law fall under the jurisdiction of the Intellectual Property and Commercial Court [VERIFY])
- fallback: The Taiwan court where the other side is located.
- walk_away: Foreign law and a foreign court. → R4
- why: Same as CPO-LAW-01.
- law: TW-338
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

---

*Drafted by AI. Not legal advice. Positions are suggested starting points and count only once someone with authority at the company approves them.*
