---
translation_of: zh-TW
code: TW
name: Republic of China (Taiwan)
scope: The Taiwan legal sources cited by the saas-tw template pack
written_by: Claude (AI)
language: en
checked_against_official_text: no
verified_date: 2026-12-11
review_date: 2027-06-11
note: >
  This file is a set of leads, not legal advice. The provisions are summarised
  in writing from the author's understanding of current law. At the time of
  writing it was not possible to connect to the Laws & Regulations Database of
  the ROC (全國法規資料庫) to check each article, so every row is marked
  official_check: pending. Before use, check each row against the current text
  in the Laws & Regulations Database, and once checked change that row to
  official_check: <date>.
---

# Taiwan legal sources (saas-tw)

The format follows `requests`: question · provision or practice · **what happens when it fails** · source · date · whether it is paid advice. The failure-consequence field is the part that makes a row "usable" rather than just "nice to look at."

For rows marked **[VERIFY]**, the author is not confident enough of the content itself; check them first.

---

## Contract formation, agency and representation

### TW-23 · What form does a contract need to be formed?
- provision: Civil Code (民法) art. 153: When the parties mutually express agreement, whether expressly or impliedly, a contract is formed. Ordinary commercial contracts do not require writing or a company seal to be formed.
- failure_mode: Emails, messaging-app messages, click-through acceptance, and signing back a quotation can all form a contract or add terms.
- source: Civil Code · official_check: pending · bought: no
- other_jurisdictions: Offer, acceptance, consideration; some contracts need writing.

### TW-24 · Can internal authority limits be used against the other side?
- provision: Civil Code art. 107: A restriction or withdrawal of authority cannot be asserted against a third party acting in good faith, unless the third party's lack of knowledge was due to negligence. Civil Code art. 169: A person who by their own conduct represents that they have granted authority to another, or who knows that another represents themselves as their agent and does not object, is liable to third parties as the principal (apparent authority).
- failure_mode: If an employee signs beyond their internal authority, the company may still be bound. The internal authority matrix is discipline, not an external line of defence; company seals and e-signature accounts are.
- source: Civil Code · official_check: pending · bought: no
- other_jurisdictions: Common-law apparent (ostensible) authority.

### TW-31 · Who represents the company?
- provision: Company Act (公司法) art. 208(3) (the chairman of the board of a company limited by shares represents the company externally); art. 108(1) (a limited company is represented by a director); art. 185 (transferring all or a major part of the business or assets, among other things, requires a special resolution of the shareholders' meeting).
- failure_mode: Where an act exceeds the power of representation, or requires a shareholders' resolution that was not passed, its validity is open to dispute.
- source: Company Act · official_check: pending · bought: no

## Liability, exclusions and liquidated damages

### TW-01 · Can liability for intent or gross negligence be excluded in advance?
- provision: Civil Code art. 222: Liability for intent or gross negligence may not be released in advance.
- failure_mode: An exclusion or cap that covers intent or gross negligence is void to that extent. Practical approach: the cap clause expressly carves out intent and gross negligence.
- source: Civil Code · official_check: pending · bought: no
- other_jurisdictions: UK UCTA 1977 reasonableness for standard terms; many US states refuse exclusions of gross negligence/wilful misconduct.

### TW-05 · What is the default scope of damages?
- provision: Civil Code art. 216: Unless the law provides otherwise or the contract agrees otherwise, damages are limited to compensating the creditor's actual loss and lost profits.
- failure_mode: Unless expressly excluded, lost profits (business losses) are within the scope of damages.
- source: Civil Code · official_check: pending · bought: no
- other_jurisdictions: Common-law remoteness (Hadley v Baxendale).

### TW-04 · What happens if liquidated damages are too high?
- provision: Civil Code art. 250(2): Unless otherwise agreed, liquidated damages are deemed to be the total amount of compensation for losses caused by non-performance. Civil Code art. 252: If the agreed liquidated damages are excessive, the court may reduce them to an appropriate amount.
- failure_mode: Excessive liquidated damages can be reduced; where they are agreed as punitive liquidated damages, damages can be claimed in addition, so total exposure may be larger than the figure on the face of the contract.
- source: Civil Code · official_check: pending · bought: no
- other_jurisdictions: Common-law penalty doctrine can strike the clause entirely (UK Cavendish v Makdessi; US reasonable pre-estimate).

### TW-09 · Can a company act as a guarantor?
- provision: Company Act art. 16: A company may not act as a guarantor except as permitted by other laws or its articles of incorporation; a responsible person who violates this is personally liable as guarantor, and must also compensate the company for any loss it suffers.
- failure_mode: Where the articles do not permit it, a company guarantee is in principle ineffective against the company, and the responsible person who signed is personally liable as guarantor.
- source: Company Act · official_check: pending · bought: no
- other_jurisdictions: No general equivalent; check articles, board authority, corporate benefit.

## Standard-form terms

### TW-02 · Can standard-form terms between businesses be held void?
- provision: Civil Code art. 247-1: Where a contract is made on terms that one party has prepared in advance for use in similar contracts, any term that releases or reduces the liability of the party who prepared the terms, increases the liability of the other party, makes the other party waive rights or restricts the exercise of their rights, or is otherwise seriously disadvantageous to the other party, is void to that extent if, in the circumstances, it is grossly unfair.
- failure_mode: What is void is "that part of the agreement," not the whole contract. In practice the courts consider the parties' economic positions and bargaining power, and between businesses the bar for finding a term "grossly unfair" is usually higher, so do not rely on it as protection in negotiation [VERIFY: recent Supreme Court views].
- source: Civil Code · official_check: pending · bought: no
- other_jurisdictions: UK UCTA 1977; US unconscionability; EU Unfair Terms Directive (B2C).

### TW-03 · What extra limits apply to consumers?
- provision: Consumer Protection Act (消費者保護法) art. 11-1 (a reasonable review period of up to 30 days must be given; if not, the terms do not form part of the contract, but the consumer may still claim that those terms do form part of the contract); art. 12 (terms that violate the principle of good faith and are grossly unfair to consumers are void).
- failure_mode: Terms in B2C subscription terms that disadvantage consumers may be void, or may not form part of the contract at all.
- source: Consumer Protection Act · official_check: pending · bought: no
- other_jurisdictions: EU/UK 14-day withdrawal right with digital-content exception (express consent + acknowledgement); UK CRA 2015 unfair terms.

### TW-30 · Is there a seven-day cancellation right for online subscriptions?
- provision: Consumer Protection Act art. 19, right of rescission for distance sales; Guidelines on Reasonable Exceptions to the Right of Rescission in Distance Sales (通訊交易解除權合理例外情事適用準則): digital content not provided on a tangible medium, or an online service that is complete once provided, is a reasonable exception if it is provided with the consumer's prior consent [VERIFY: subparagraph and requirements].
- failure_mode: Without prior consent, the consumer may claim the right to cancel unconditionally within seven days.
- source: Consumer Protection Act and the guidelines issued under it · official_check: pending · bought: no
- other_jurisdictions: EU/UK 14-day withdrawal right with digital-content exception (express consent + acknowledgement); UK CRA 2015 unfair terms.

## Intellectual property

### TW-06 · Who owns code written by a contractor?
- provision: Copyright Act (著作權法) art. 12: For a work completed by a person commissioned and paid by another, other than a work made by an employee in the course of employment, the commissioned person is the author, unless the contract provides that the commissioning party is the author. The economic rights belong to the commissioned person or the commissioning party as agreed in the contract; if there is no agreement, they belong to the commissioned person, but the commissioning party may use the work.
- failure_mode: **Without an agreement, the economic rights belong to the contractor.** The company only has a right to use the work; it cannot exclude others, and it will struggle to prove ownership in due diligence.
- source: Copyright Act · official_check: pending · bought: no
- other_jurisdictions: US work-made-for-hire covers employees and only nine commissioned categories, so software from contractors needs a written assignment; UK CDPA s.11 the author owns commissioned works; moral rights: UK allows waiver, Taiwan uses a covenant not to exercise.

### TW-07 · Who owns code written by an employee?
- provision: Copyright Act art. 11: For a work completed by an employee in the course of employment, the employee is the author, unless the contract provides that the employer is the author. Where the employee is the author, the economic rights belong to the employer, unless the contract provides that they belong to the employee.
- failure_mode: Without an agreement, the employee is the author and keeps the moral rights. Although the economic rights belong to the company, it is still advisable to agree that the company is the author, or that moral rights will not be exercised.
- source: Copyright Act · official_check: pending · bought: no
- other_jurisdictions: Most jurisdictions vest employee works/inventions in the employer in the course of employment, but confirm locally and take assignments anyway.

### TW-08 · Who owns inventions and patents?
- provision: Patent Act (專利法) art. 7 (for an invention made by an employee in the course of employment, the right to apply for a patent and the patent belong to the employer, unless the contract provides otherwise; where a person is commissioned and paid to carry out research and development, it follows the parties' contract, and if there is no agreement it belongs to the inventor, but the commissioning party may exploit it); art. 8 (inventions made outside the course of employment).
- failure_mode: Where outsourced R&D has no agreement, the right to apply for a patent belongs to the commissioned inventor.
- source: Patent Act · official_check: pending · bought: no
- other_jurisdictions: Most jurisdictions vest employee works/inventions in the employer in the course of employment, but confirm locally and take assignments anyway.

### TW-28 · What counts as a trade secret?
- provision: Trade Secrets Act (營業秘密法) art. 2: not known to persons generally involved with that type of information; has actual or potential economic value because of its secrecy; and the owner has taken reasonable steps to keep it secret. Art. 10 (forms of infringement); art. 13-1 onward (criminal liability).
- failure_mode: Without reasonable steps to keep it secret (confidentiality clauses, access controls, marking), the information is not protected by the Trade Secrets Act.
- source: Trade Secrets Act · official_check: pending · bought: no
- other_jurisdictions: US DTSA and UK Trade Secrets (Enforcement, etc.) Regulations 2018 also require reasonable steps to keep secret.

## Labour

### TW-12 · Could a contractor be treated as an employee?
- provision: Labor Standards Act (勞動基準法) art. 2 (definitions of worker and labour contract); J.Y. Interpretation No. 740 (釋字第740號) of the Judicial Yuan (司法院), which looks at personal, economic, and organisational subordination; the Ministry of Labor (勞動部) also has guidelines for identifying labour contracts [VERIFY: current version].
- failure_mode: If it is found to be a labour contract, the company must make up obligations such as labour insurance, national health insurance, labour pension contributions, overtime pay, and severance pay.
- source: Labor Standards Act; Judicial Yuan interpretation · official_check: pending · bought: no
- other_jurisdictions: US tests vary by state (e.g., California ABC test) and IRS; UK employment status and IR35.

### TW-13 · What are the requirements for a post-employment non-compete?
- provision: Labor Standards Act art. 9-1: the employer has a legitimate business interest that deserves protection; the worker's position or duties give access to or use of trade secrets; the period, area, scope of occupational activities, and prospective employers covered by the non-compete do not exceed a reasonable range; and the employer gives the worker reasonable compensation for losses from not competing. The period may not exceed two years.
- failure_mode: If the requirements are not met, the agreement is void.
- source: Labor Standards Act · official_check: pending · bought: no
- other_jurisdictions: US state law varies (California generally void); UK restraint-of-trade reasonableness test.

## Personal data

### TW-14 · What is the status of a party entrusted to process personal data? What must the entrusting party supervise?
- provision: Personal Data Protection Act (個人資料保護法, PDPA) art. 4: A person entrusted by a government agency or non-government agency to collect, process, or use personal data is, within the scope of this Act, deemed to be the entrusting agency. Enforcement Rules of the Personal Data Protection Act (個人資料保護法施行細則) art. 8: When entrusting another to collect, process, or use personal data, the entrusting agency must appropriately supervise the entrusted party, covering at least: the intended scope, categories, specific purposes, and period of collection, processing, or use; the security measures taken by the entrusted party; where there is sub-entrustment, the agreed sub-entrusted party; notice to the entrusting agency and remedial measures when the entrusted party or its employees breach the rules; any matters on which the entrusting agency reserves the right to give instructions; and, when the entrustment ends or is terminated, return of media containing personal data and deletion of personal data the entrusted party holds in stored form.
- failure_mode: If the entrusting party fails its duty to supervise, it is responsible for the entrusted party's unlawful processing; if the entrusted party goes beyond the scope of the entrustment, it bears responsibility for that collection, processing, or use itself.
- source: Personal Data Protection Act and its Enforcement Rules · official_check: pending · bought: no
- other_jurisdictions: GDPR Art. 28; US state privacy laws (CCPA/CPRA service-provider terms).

### TW-15 · Can personal data be transferred abroad?
- provision: PDPA art. 21: For international transfers by non-government agencies, the central competent authority for the relevant industry may restrict them in certain cases (where major national interests are involved, where an international treaty or agreement has special provisions, where the receiving country lacks proper laws protecting personal data so that data subjects' rights may be harmed, or where the transfer is an indirect way to evade this Act).
- failure_mode: Not prohibited in principle, but the competent authorities for specific industries may already have issued restriction orders; after the Personal Data Protection Commission is set up, there is a transition period in how supervisory duties are divided [VERIFY: the provision and competent authority after the 2025 amendment].
- source: Personal Data Protection Act · official_check: pending · bought: no
- other_jurisdictions: GDPR Chapter V.

### TW-16 · What level of security is required?
- provision: PDPA art. 27: Non-government agencies holding personal data files must adopt appropriate security measures; the central competent authority for the industry may designate non-government agencies to set up a security maintenance plan for personal data files or procedures for handling them, and may issue related regulations [VERIFY: name of the industry-specific regulations that apply to SaaS businesses].
- failure_mode: Breach brings administrative fines, which may be imposed for each violation [VERIFY: amounts after the 2023 amendment].
- source: Personal Data Protection Act · official_check: pending · bought: no

### TW-17 · Who must be notified of a personal data breach?
- provision: The 2025 PDPA amendment (passed on third reading by the Legislative Yuan (立法院) in 2025) adds or strengthens duties of notice, response, and record-keeping for breach incidents, and adjusts the competent authority in line with the establishment of the Personal Data Protection Commission (個人資料保護委員會) [VERIFY: article numbers, notice deadline, effective date, subsidiary regulations]. Before the amendment, the Enforcement Rules already required investigating after an incident and notifying data subjects by appropriate means.
- failure_mode: Failing to notify as required brings administrative fines, and the authority may order correction within a deadline and fine for each violation (news reports cite NT$20,000 to NT$200,000 [VERIFY]).
- source: News reports of the Legislative Yuan's third reading (United Daily News online, Central News Agency, 2025); official text still to be checked · official_check: pending · bought: no
- other_jurisdictions: GDPR Art. 33 (72 hours to authority).

### TW-18 · Can customer data be used for other purposes?
- provision: PDPA art. 20 (non-government agencies must use personal data within the necessary scope of the specific purpose for which it was collected; use for other purposes requires a statutory ground); art. 11(3) (when the specific purpose no longer exists or the period expires, the data must be deleted, or processing or use stopped, on the agency's own initiative or at the data subject's request); art. 6 (special categories: medical records, medical treatment, genetics, sex life, health examinations, and criminal records); Enforcement Rules art. 17 ("unable to identify a specific data subject" means that the specific individual cannot be identified, through codes, anonymisation, hiding part of the data, or other means).
- failure_mode: Use for another purpose without consent (for example, training a general-purpose model on personal data that customers uploaded) may be unlawful. Aggregated data that truly cannot identify anyone is not bound by the PDPA, but the actual threshold for "de-identification" needs to be assessed.
- source: Personal Data Protection Act and its Enforcement Rules · official_check: pending · bought: no
- other_jurisdictions: GDPR Art. 9.

## Special rules for named contract types

### TW-10 · Can a mandate be terminated at any time?
- provision: Civil Code art. 549: Either party may terminate a mandate contract at any time; a party who terminates at a time that is unfavourable to the other party is liable for damages, unless the termination was unavoidable for reasons not attributable to that party.
- failure_mode: Where consulting, operations support, and similar services are found to be mandates, the customer may claim a right to terminate at any time; practice is divided on whether this termination right can be excluded by agreement [VERIFY].
- source: Civil Code · official_check: pending · bought: no
- other_jurisdictions: Civil-law specific; common law has termination for convenience only if agreed.

### TW-11 · Can the commissioning party in a contract for work terminate partway?
- provision: Civil Code art. 511: Before the work is completed, the commissioning party may terminate the contract at any time, but must compensate the contractor for losses caused by the termination.
- failure_mode: A custom-development customer can terminate before completion; without an agreed method for calculating compensation, disputes are likely.
- source: Civil Code · official_check: pending · bought: no
- other_jurisdictions: Civil-law specific; common law has termination for convenience only if agreed.

### TW-33 · What warranty against defects applies to a contract for work?
- provision: Civil Code art. 492 onward (the contractor's warranty against defects, repair, reduced fee, rescission); art. 498 (period for discovering defects, in principle one year after the work is delivered).
- failure_mode: Without an agreed warranty period and method, the statutory rules apply, and the period and scope may differ from what the parties expect.
- source: Civil Code · official_check: pending · bought: no

### TW-32 · Can a contract be transferred to someone else?
- provision: Civil Code art. 294 (claims may be assigned, except where their nature does not allow it or the parties have specially agreed that they may not be assigned); art. 297 (the debtor must be notified); transferring a whole contractual position (assumption of contract) requires the other party's consent in practice.
- failure_mode: Without an agreement, transferring contracts after the company is acquired or restructured may require every customer's consent.
- source: Civil Code · official_check: pending · bought: no

### TW-27 · Can prices be raised if costs surge?
- provision: Civil Code art. 227-2: If, after a contract is formed, circumstances change in a way that could not have been foreseen at the time, and keeping the original effects would be grossly unfair, a party may apply to the court to increase or reduce performance or change other original effects.
- failure_mode: The threshold is high and it requires litigation; it cannot replace a price-adjustment clause in the contract.
- source: Civil Code · official_check: pending · bought: no

## Payment and limitation periods

### TW-26 · How much late-payment interest can be agreed?
- provision: Civil Code art. 203 (statutory interest rate of 5% per year); art. 205 (where agreed interest exceeds 16% per year, the agreement is void as to the excess).
- failure_mode: The part above 16% is void.
- source: Civil Code · official_check: pending · bought: no
- other_jurisdictions: Local usury and late-payment statutes; limitation periods (UK 6 years; US 3–6 by state).

### TW-25 · When do receivables become time-barred?
- provision: Civil Code art. 125 (general period of 15 years); art. 127 (short 2-year period, covering among other things "remuneration and advances of technicians and contractors" and "the price of goods and products supplied by merchants, manufacturers, and craftsmen").
- failure_mode: Whether SaaS subscription fees fall under the general or the short period may be disputed [VERIFY]; the conservative approach is to treat 2 years as the limit for collection.
- source: Civil Code · official_check: pending · bought: no
- other_jurisdictions: Local usury and late-payment statutes; limitation periods (UK 6 years; US 3–6 by state).

## Governing law and dispute resolution

### TW-21 · Can the parties freely choose the governing law?
- provision: Act Governing the Choice of Law in Civil Matters Involving Foreign Elements (涉外民事法律適用法) art. 20(1): For a juridical act that gives rise to obligations, its formation and effect are governed by the law the parties intend to apply.
- failure_mode: Where there is a foreign element, the parties may choose; the effect of choosing foreign law for a purely domestic transaction is doubtful.
- source: Act Governing the Choice of Law in Civil Matters Involving Foreign Elements · official_check: pending · bought: no
- other_jurisdictions: EU Rome I; Taiwan is not a party to the New York Convention.

### TW-22 · What are the requirements for agreed jurisdiction and arbitration?
- provision: Code of Civil Procedure (民事訴訟法) art. 24 (the parties may agree on the court of first instance, limited to actions arising from a specific legal relationship, and the agreement must be evidenced in a document); Arbitration Act (仲裁法) art. 1 (an arbitration agreement must be in writing); recognition of foreign arbitral awards, Arbitration Act art. 47 onward.
- failure_mode: A jurisdiction agreement not evidenced in a document may be ineffective; a judgment or arbitral award obtained outside Taiwan requires a separate recognition procedure to be enforced in Taiwan, and vice versa.
- source: Code of Civil Procedure; Arbitration Act · official_check: pending · bought: no
- other_jurisdictions: EU Rome I; Taiwan is not a party to the New York Convention.

## Electronic signatures and stamp tax

### TW-19 · Are electronic signatures valid?
- provision: Electronic Signatures Act (電子簽章法) (amended 2024): where laws require writing or a signature, electronic documents and electronic signatures may be used, and their effect may not be denied solely because they are electronic; the counterparty must have a reasonable opportunity to refuse, and is presumed to consent if it does not refuse; digital signatures (with a certificate issued by a certification authority) are presumed to be the person's own signature or seal. Some documents are excluded under law or regulations authorised by law [VERIFY: article numbers and excluded items].
- failure_mode: For excluded documents, signing electronically may not meet the legally required form.
- source: Electronic Signatures Act; Lee and Li Attorneys-at-Law (理律法律事務所) 2024 legal update summary · official_check: pending · bought: no
- other_jurisdictions: US ESIGN/UETA, EU eIDAS, UK Electronic Communications Act 2000.

### TW-20 · Do contracts need stamp tax?
- provision: Stamp Tax Act (印花稅法): a written deed of contract for work must bear revenue stamps at one-thousandth of the amount [VERIFY: article number]. **Unresolved: no general Ministry of Finance ruling was found on whether a contract signed only electronically, with no paper document, needs stamps.** The one order found, 台財稅字第10404573930號 of 2015-07-09, treats government procurement e-contracts signed electronically as documents made in Taiwan, to be taxed or exempted under the law. Have an accountant confirm before relying on e-signing to avoid stamp tax [VERIFY]. The manufacturing-tw pack's TW-20 carries the same note.
- failure_mode: A paper contract for work without sufficient stamp tax leads to back tax and a fine.
- source: Stamp Tax Act; Ministry of Finance order 台財稅字第10404573930號 (2015-07-09) · official_check: pending · bought: no
- other_jurisdictions: Taiwan-specific; most jurisdictions none for ordinary commercial contracts.

## Regulated customers

### TW-34 · What will financial institution customers ask for?
- provision: The Financial Supervisory Commission (金融監督管理委員會) has rules on the outsourcing of operations by banks, insurers, securities firms, and others (for example the Regulations Governing Internal Operating Systems and Procedures for the Outsourcing of Financial Institution Operation (金融機構作業委託他人處理內部作業制度及程序辦法) [VERIFY: current name and article numbers]), which usually require: that the competent authority may audit the service provider; restrictions on data storage and transfer; transition assistance after termination; and limits on sub-outsourcing.
- failure_mode: The customer cannot accept a contract that does not meet the outsourcing rules; if we promise and cannot deliver, it is a breach.
- source: FSC regulations · official_check: pending · bought: no
- other_jurisdictions: EU DORA, EBA outsourcing guidelines; US interagency third-party risk guidance.

### TW-35 · Can government customers' contracts be negotiated?
- provision: Government Procurement Act (政府採購法) (applies to procurement by government agencies, public schools, and state-owned enterprises); contracts mostly use the competent authority's templates, and the rules on liquidated damages, acceptance, and guarantees are mostly non-negotiable [VERIFY].
- failure_mode: Bidding or signing without understanding the procurement process may expose you to high liquidated damages and the risk of suspension from public tenders.
- source: Government Procurement Act · official_check: pending · bought: no
- other_jurisdictions: US FAR, UK Procurement Act 2023.

### TW-29 · Do exclusivity and most-favoured-customer clauses raise competition law issues?
- provision: Fair Trade Act (公平交易法) art. 20: An enterprise may not deal with a trading counterpart on condition of improperly restricting that counterpart's business activities, where this is likely to restrict competition [VERIFY: subparagraph].
- failure_mode: At startup scale this is usually not a problem; where there is market power, exclusivity or MFN clauses need separate assessment.
- source: Fair Trade Act · official_check: pending · bought: no
- other_jurisdictions: Sherman Act / TFEU Art. 101–102.

---

## Checklist (before open-source release)

- [ ] Check each row against the current text in the Laws & Regulations Database and update `official_check`
- [ ] Check the [VERIFY] rows first: TW-02, TW-10, TW-15, TW-16, TW-17, TW-19, TW-20, TW-25, TW-29, TW-30, TW-34, TW-35
