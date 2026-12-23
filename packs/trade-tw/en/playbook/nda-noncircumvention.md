---
translation_of: zh-TW
file: playbook/nda-noncircumvention
contract_type: Confidentiality and non-circumvention agreements (NCNDA)
posture: both
decision_type: nda.mutual_our_paper / nda.other
pack: trade-tw@0.1.0
language: en
---

# Playbook: Confidentiality and Non-Circumvention

What a trading company mainly needs to protect is not technology, but **who the supplier is, who the buyer is, and what the price is**. Once that information is out, the buyer can go straight to the factory, and the factory can go straight to the buyer. That is why confidentiality agreements in the trading business usually add "non-circumvention".

First, the reality of non-circumvention: **it is hard to enforce**. Proving that the other side met the party through us, and deliberately cut us out, is very difficult. So this playbook recommends treating non-circumvention as a deterrent, and relying for real protection on **the order in which information is disclosed** (sign first, then give names; the original supplier does not appear on shipping documents).

**Every row is `state: template`.**

---

### NDA-TYPE-01 · Which form to use
- dimension: CONF
- position: Use our mutual confidentiality agreement (including the non-circumvention clause); if it is mutual and unmodified, it is `nda.mutual_our_paper` and the Sales Manager may approve it.
- fallback: The other side's form, compared against NDA-DIR-01 through NDA-LAW-01, then sent as `nda.other`.
- walk_away: —
- mirror: —
- why: With our own form, each time we only need to check "has anything changed".
- law: TW-28
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### NDA-DIR-01 · One-way or mutual
- dimension: CONF
- position: Mutual.
- fallback: Where only the other side discloses, accept a one-way agreement (with us as recipient), but check that NDA-TERM-01 and NDA-DEF-01 are reasonable.
- walk_away: We are to disclose customer or supplier lists, but have signed only a one-way agreement protecting the other side.
- mirror: —
- why: In trade, both sides disclose lists and prices.
- law: TW-28
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### NDA-NC-01 · Non-circumvention
- dimension: CONF
- position: During the agreement and for [FILL: 24] months after it ends, the recipient may not deal directly or indirectly with suppliers or customers introduced by the discloser (as listed in writing), unless the discloser consents in writing or the recipient can prove it had dealings with them before the disclosure.
- fallback: On breach, the recipient pays the commission or profit the discloser would otherwise have earned (calculated on the previous [FILL: 12] months of transactions), rather than a fixed penalty.
- walk_away: There is no written list, or "indirectly" is defined so broadly that it covers all of the other side's affiliates and all products.
- mirror: OEM-NC-01
- why: The difficulty in enforcing non-circumvention clauses is proof; a written list is the only reliable evidence. A restriction that is too long or too broad may be found unreasonable and held void or reduced.
- law: TW-04 · TW-28
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### NDA-DEF-01 · Definition of confidential information
- dimension: CONF
- position: Includes the identity and contact details of suppliers and customers, prices, terms and specifications, whether or not marked "confidential".
- fallback: Written information must be marked "confidential"; oral disclosures are confirmed in writing within [FILL: 30] days.
- walk_away: —
- mirror: —
- why: In trade, most confidential information flows through emails and messages, and few people mark each one.
- law: TW-28
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### NDA-TERM-01 · Term
- dimension: TERM
- position: Agreement term of [FILL: 2] years; confidentiality obligations continue for [FILL: 3] years after the agreement ends; trade secrets stay protected for as long as they remain trade secrets.
- fallback: Confidentiality obligations continue for 2 years after the agreement ends.
- walk_away: A perpetual confidentiality obligation, where the other side is a potential competitor.
- mirror: —
- why: A reasonable term is more likely to be accepted by a court or arbitral tribunal.
- law: TW-28
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### NDA-MEAS-01 · Reasonable confidentiality measures (what we must do ourselves)
- dimension: CONF
- position: Inside the company: keep supplier and customer lists and price lists in access-controlled folders; mark quotes and lists "confidential" when sending them out; have employees sign a confidentiality undertaking when they join; recover accounts and data when they leave.
- fallback: —
- walk_away: —
- mirror: —
- why: Trade Secrets Act (營業秘密法) §2 requires that "the owner has taken reasonable measures to keep it secret" for information to count as a trade secret. If the company doesn't protect the information itself, however well the contract is written, it may not count as a trade secret in law. The Taiwan Intellectual Property Office (TIPO)'s "TIPO Trade Secret Protection Practical Handbook" (營業秘密保護實務教戰手冊) has a checklist that small and medium-sized businesses can follow directly.
- law: TW-28
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### NDA-LAW-01 · Governing law and dispute resolution
- dimension: LAW
- position: Taiwan law; arbitration in Taipei under the Chinese Arbitration Association, Taipei (CAA), with the right to apply to the court for a provisional injunction.
- fallback: Arbitration in the other side's location.
- walk_away: Exclusive jurisdiction of the courts of the other side's country, while we are the party most likely to need to sue. → R4
- mirror: EXP-DISP-01
- why: When confidentiality or non-circumvention is breached, we are the claimant.
- law: TW-21 · TW-119
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

---

## The order of disclosure (more useful than the contract)

1. Before the confidentiality and non-circumvention agreement is signed, talk only about products and specifications, not the names of suppliers or customers;
2. After signing, list in an annex to the agreement the names to be disclosed this time;
3. On shipping documents (bill of lading, packing list, certificate of origin), use our name as exporter and consignee as far as practicable (for example, through triangular trade);
4. Direct contact between the factory and the buyer is arranged by us, with us copied.

---

*Drafted by AI. Not legal advice.*
