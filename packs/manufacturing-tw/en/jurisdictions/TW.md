---
translation_of: zh-TW
file: jurisdictions/TW
pack: manufacturing-tw@0.1.0
code: TW
name: Republic of China (Taiwan)
scope: The Taiwan legal sources cited by the manufacturing-tw template pack
language: en
written_by: Claude (AI)
verified_date: 2026-12-11
review_date: 2027-06-11
note: >
  This file is a set of leads, not legal advice. Rows marked with an official_check
  date were checked against the official text on that date. Civil Code articles were
  checked against the Ministry of Justice Laws and Regulations Retrieving System
  (法務部主管法規查詢系統, mojlaw.moj.gov.tw; Civil Code amended 115-08-17, i.e. 2026-08-17);
  other laws were checked against the Laws & Regulations Database of the ROC
  (全國法規資料庫, law.moj.gov.tw). Rows marked [VERIFY] have not been checked;
  check them before use. The provision text in this English version is a close
  English paraphrase of the statute, not an official translation.
---

# Taiwan legal sources (manufacturing-tw)

The format follows `requests`: question · provision · **what happens when it fails** · source · check date. The failure-consequence field is the part that makes a row "usable" rather than just "nice to look at".

Row ids follow `packs/README.md`: a legal point that another industry pack already covers keeps the same `TW-` id (for example TW-01, TW-20), and points new to this pack are numbered from `TW-300`.

---

## Contract formation, agency and representation

### TW-23 · What form does a contract need to be formed?
- provision: Civil Code (民法) §153 I: Where the parties mutually express agreement, whether expressly or impliedly, a contract is formed.
- failure_mode: Purchase orders, order acknowledgements, emails and LINE messages can all form a contract.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

### TW-302 · When the quotation and the purchase order have different terms, whose terms count?
- provision: Civil Code §160 II: An acceptance that expands, limits or otherwise changes the offer is deemed a rejection of the original offer and a new offer.
- failure_mode: If the customer's purchase order changes the terms of your quotation, it is a new offer; if you then ship, you may have accepted its terms.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

### TW-303 · Does shipping without replying count as acceptance?
- provision: Civil Code §161 I: Where, by custom or by the nature of the matter, acceptance need not be notified, the contract is formed when, within a reasonable time, there is a fact from which acceptance can be inferred.
- failure_mode: Shipping against a purchase order may be treated as a fact of acceptance. Whether this applies depends on trade custom and the individual case [VERIFY: case law and court practice].
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

### TW-24 · Can internal authority limits be used against the other side?
- provision: Civil Code §107: A restriction or withdrawal of authority cannot be asserted against a third party acting in good faith, unless the third party's lack of knowledge was due to negligence. Civil Code §169: A person who by their own conduct represents that they have granted authority to another, or who knows that another represents themselves as their agent and does not object, is liable to third parties as the principal (apparent authority), unless the third party knew or could have known otherwise.
- failure_mode: If an employee signs beyond their internal authority, or a department seal is used to sign externally for a long time without the company objecting, the company may still be bound.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

### TW-305 · Who represents the company? What needs a shareholders' meeting?
- provision: Company Act (公司法) §208 III (the chairman of the board of a company limited by shares represents the company externally); §108 I (a limited company is run and represented by a director, and its articles may provide for a chairman to represent it externally); §185 I (transferring all or a major part of the business or assets, among other things, requires a special resolution of the shareholders' meeting).
- failure_mode: Where a shareholders' resolution is required but was not passed, the validity of the act is open to dispute.
- source: Company Act (amended 114-12-26, i.e. 2025-12-26) · official_check: 2026-12-11

### TW-09 · Can the company act as a guarantor or lend money to others?
- provision: Company Act §16: Unless other laws or its articles of incorporation allow it to give guarantees, a company may not act as a guarantor; if it does, the responsible person of the company is personally liable under the guarantee. §15: A company's funds may not be lent to others, except to companies or firms with which it has business dealings, or where short-term financing is needed (not more than 40% of the lending company's net worth); if this is breached, the responsible person and the borrower are jointly liable for repayment.
- failure_mode: Guaranteeing for a customer or an affiliate, or lending money to a supplier for working capital, may make the responsible person personally liable.
- source: Company Act · official_check: 2026-12-11

## Liability, exclusions and liquidated damages

### TW-01 · Can liability for intent or gross negligence be excluded in advance?
- provision: Civil Code §222: Liability for intent or gross negligence may not be released in advance.
- failure_mode: An exclusion or cap that covers intent or gross negligence is void to that extent. The cap clause should expressly carve out both.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

### TW-05 · What is the default scope of damages?
- provision: Civil Code §216: Unless the law provides otherwise or the contract agrees otherwise, damages are limited to compensating the creditor's actual loss and lost profits; profits that could be expected in the ordinary course, or from plans, equipment or other special circumstances already in place, are deemed lost profits.
- failure_mode: If not excluded, the customer's line-down losses and business losses may be within the scope of damages.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

### TW-309 · Are liquidated damages added on top? What if they are too high?
- provision: Civil Code §250: Unless otherwise agreed, liquidated damages are deemed the total damages for non-performance; where they are payable for failure to perform at the proper time, the creditor may demand performance and the liquidated damages are deemed the total damages for delay. §251: Where the obligation has been partly performed, the court may reduce the liquidated damages in proportion to the benefit received. §252: Where the agreed liquidated damages are excessive, the court may reduce them to a reasonable amount.
- failure_mode: If the contract says "in addition to liquidated damages, the buyer may still claim damages", the liquidated damages become punitive and your total exposure is the liquidated damages plus all damages. You can ask a court to reduce excessive liquidated damages, but only in litigation.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

### TW-02 · Can a large customer's standard terms be void?
- provision: Civil Code §247-1: Where a contract is made on terms one party prepared for use in contracts of the same kind, any term that releases or reduces the preparing party's liability, increases the other party's liability, makes the other party waive or limit its rights, or is otherwise seriously disadvantageous to the other party, is void to that extent if, in the circumstances, it is clearly unfair.
- failure_mode: This can also apply between businesses, but courts consider both sides' bargaining power and whether there was room to negotiate [VERIFY: Supreme Court views]. Don't treat it as protection in negotiation.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

## Delay and impossibility of performance

### TW-311 · When does delay start? Am I liable even if it isn't my fault?
- provision: Civil Code §229 I: Where performance has a fixed date, the debtor is liable for delay from the time that date passes; where there is no fixed date, the debtor is liable for delay from the time it receives a demand and still does not perform. §230: Where performance is not made for a reason not attributable to the debtor, the debtor is not liable for delay.
- failure_mode: Once a firm delivery date passes, you are in delay. Delays in customer-designated or customer-supplied materials, or force majeure, may not be attributable to you, but you must prove it. Writing it into the contract is easier than arguing it afterwards.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

### TW-312 · What do I owe for delay? Can the customer refuse the goods?
- provision: Civil Code §231: Where the debtor is in delay, the creditor may claim damages caused by the delay; during the delay the debtor is also liable for damage caused by force majeure, unless it can prove the damage would have happened even without the delay. §232: Where performance after the delay is of no benefit to the creditor, the creditor may refuse it and claim damages for non-performance.
- failure_mode: For seasonal goods or parts timed to a customer's product launch, late delivery may lead to the whole batch being rejected and a claim for all damages.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

### TW-313 · Can the customer terminate without first demanding performance?
- provision: Civil Code §254: Where one party delays performance, the other may set a reasonable period and demand performance, and may terminate the contract if performance is not made within that period. §255: Where, by the nature of the contract or the parties' expressed intention, the purpose of the contract cannot be achieved unless performance is made at a set time, and one party does not perform on time, the other may terminate without the demand under the previous article.
- failure_mode: If the contract says "time of delivery is of the essence" or similar, one day's delay lets the customer terminate without a demand (it still has to declare termination).
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

### TW-314 · Do subcontractors' and suppliers' delays count as mine?
- provision: Civil Code §224: Where the debtor's agent or person used to perform acts intentionally or negligently in performing the obligation, the debtor is liable as if for its own intent or negligence, unless the parties agree otherwise.
- failure_mode: A subcontract processor is usually your person used to perform, so its negligence is your negligence. Whether a raw material supplier counts as a person used to perform is disputed in practice [VERIFY: case law and court practice]. This rule **can be changed by contract**.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

### TW-315 · When performance becomes impossible, can my claim against upstream be handed to the customer?
- provision: Civil Code §225: Where performance becomes impossible for a reason not attributable to the debtor, the debtor is released from the obligation to perform; where the debtor thereby has a claim for damages against a third party, the creditor may ask for that claim to be assigned to it, or for anything received as compensation to be handed over.
- failure_mode: This is one kind of "upstream-downstream alignment" built into the law; in practice it is more common to agree in the contract that upstream compensates us for amounts deducted from us.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

### TW-27 · Can prices be adjusted when raw material prices soar?
- provision: Civil Code §227-2 I: Where, after a contract is formed, circumstances change in a way that could not have been foreseen at the time, and keeping the original effect would be clearly unfair, a party may apply to the court to increase or reduce performance or change the other original effects.
- failure_mode: The threshold is high and you have to apply to a court. An index-linked price adjustment clause in the contract is more reliable.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

## Sale of goods: delivery, risk and warranty against defects

### TW-317 · Who bears the loss if goods are lost in transit?
- provision: Civil Code §348: The seller must deliver the goods and enable the buyer to acquire ownership. §373: The benefit and risk of the goods pass to the buyer from delivery, unless the contract provides otherwise. §374: Where the buyer asks for the goods to be sent to a place other than the place of performance, the risk passes to the buyer from the time the seller hands the goods to the carrier.
- failure_mode: If goods are held in a customer's VMI warehouse and it is agreed that "delivery happens only when the goods are drawn", the risk of loss in the warehouse may still be yours.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

### TW-318 · How quickly must the customer inspect? What if it doesn't?
- provision: Civil Code §354: The seller warrants that, when risk passes, the goods are free of defects that destroy or reduce their value, ordinary usefulness or contractually intended usefulness, and that they have any warranted quality. §356: The buyer must inspect the goods promptly, by the ordinary procedure suited to their nature, and notify the seller immediately of any defect found; if it fails to notify, it is deemed to have accepted the goods, except for defects that ordinary inspection could not reveal; defects that cannot be found immediately must be notified as soon as they are discovered. §357: The previous article does not apply where the seller intentionally concealed the defect.
- failure_mode: This is the seller's most important statutory protection, and customer contracts often exclude it in one sentence. As a buyer, you also have to inspect and notify within the time limit.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

### TW-319 · How long can warranty claims be made? Can the warranty be excluded by agreement?
- provision: Civil Code §359: Where goods are defective, the buyer may rescind the contract or ask for a price reduction, but where rescission would be clearly unfair, only a price reduction is available. §360: Where the goods lack a warranted quality or the seller intentionally concealed a defect, the buyer may claim damages for non-performance. §365: The right to rescind or to ask for a price reduction lapses if not exercised within six months after notice under §356, or five years after delivery of the goods (the six-month limit does not apply where the seller intentionally concealed the defect). §366: A special agreement excluding or limiting the warranty against defects is void if the seller intentionally concealed the defect.
- failure_mode: Without an agreed warranty period, exposure can run up to five years after delivery. If a warranted quality (performance stated in the specifications) is not met, the buyer can claim damages, not just return the goods.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

## Contracts for work: subcontract processing, development, installation

### TW-320 · What kind of contract is subcontract processing? How are defects handled?
- provision: Civil Code §490: A contract for work is one in which one party agrees to complete a certain work for the other, and the other agrees to pay a fee once the work is completed; where the contractor is to supply the materials, the value of the materials is presumed to be part of the fee. §492: The contractor must ensure the work has the agreed quality and is free of defects. §493: Where the work is defective, the commissioning party may set a reasonable period and demand repair; if the contractor does not repair in time, the commissioning party may repair it itself and claim the necessary costs. §494: Where the contractor does not or cannot repair, the commissioning party may rescind the contract or ask for a reduced fee (it may not rescind for a minor defect). §495: Where the defect is attributable to the contractor, the commissioning party may also claim damages.
- failure_mode: The remedy for processing defects is repair first, then a fee reduction or rescission; to claim damages directly, the defect must be attributable to the processor.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

### TW-321 · Contracts for work: discovery period, delay, payment and early termination
- provision: Civil Code §498: A defect discovered more than one year after the work is delivered cannot be asserted. §502: Where the work is completed late for a reason attributable to the contractor, the commissioning party may ask for a reduced fee or damages for delay; where completion by a particular deadline is essential to the contract, it may rescind the contract. §505: The fee is payable when the work is delivered. §511: Before the work is completed, the commissioning party may terminate the contract at any time, but must compensate the contractor for the resulting damage.
- failure_mode: The one-year discovery period is often shorter than the warranty period you give your customer; extend it by contract.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

## Payment, limitation periods and credit

### TW-25 · When does a claim for the price of goods become time-barred?
- provision: Civil Code §127: The following claims lapse if not exercised for two years: ... item 7, fees and advances of engineers and contractors; item 8, the price of goods and products supplied by merchants, manufacturers and craftsmen.
- failure_mode: The price of goods and processing fees have only a **two-year** limitation period. For customers with long-overdue accounts, demand payment, obtain an acknowledgement or sue within two years.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

> **Jurisdiction swap:** Limitation periods for the price of goods differ widely between legal systems; check the governing law's period rather than assuming two years.

### TW-26 · How much late-payment interest can be agreed?
- provision: Civil Code §205: Where the agreed interest rate exceeds 16% per year, the agreement is void as to the excess.
- failure_mode: Anything above 16% is void.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

### TW-324 · Can I stop shipping when a customer's finances deteriorate?
- provision: Civil Code §264: A party to a contract with mutual obligations may refuse its own performance until the other party performs in return, unless it is obliged to perform first. §265: Where the party obliged to perform first finds that the other party's assets have clearly diminished since the contract was made, so that counter-performance is at risk, it may refuse its own performance until the other party performs or provides security.
- failure_mode: With monthly-statement customers, you perform first. When a customer's finances deteriorate significantly, you can suspend shipments under §265, but you must be able to prove the assets have "clearly diminished". An express suspension right in the contract is safer.
- source: Civil Code · official_check: 2026-12-11 (mojlaw)

### TW-325 · Can molds held by someone else be retained against me?
- provision: Civil Code §928 I: A creditor in possession of another's movable property may retain it where the claim is connected with that property and has fallen due but has not been paid. §589: A deposit is a contract in which one party hands a thing to the other and the other agrees to keep it.
- failure_mode: If you hold a customer's molds and the customer owes you money, you may be able to retain them; conversely, a processor may retain your molds and materials. The contract can exclude or limit this right.
- source: Civil Code · official_check: 2026-12-11 (mojlaw; §928 last amended in ROC year 96, i.e. 2007)

### TW-326 · Is a supplier's retention of title valid?
- provision: Chattel Secured Transactions Act (動產擔保交易法) §5 I: A chattel secured transaction must be made by written contract, and cannot be asserted against a third party acting in good faith unless registered. §26: A conditional sale is a transaction in which the buyer takes possession of the movable property first and acquires ownership only once part or all of the price has been paid or a specified condition is met.
- failure_mode: Under a registered conditional sale, the seller can assert its rights against your creditors and transferees; both equipment and raw materials may be taken back.
- source: Chattel Secured Transactions Act (pcode G0380024, amended 96-07-11, i.e. 2007-07-11) · official_check: 2026-12-11

## Intellectual property and trade secrets

### TW-28 · What counts as a trade secret? What can be done if it leaks?
- provision: Trade Secrets Act (營業秘密法) §2: Methods, techniques, processes, formulas, programs, designs or other information usable in production, sales or business that are not known to people generally involved with that kind of information, have economic value because they are secret, and whose owner has taken reasonable confidentiality measures. §10: Acquiring, using or disclosing a trade secret by improper means (including breach of a confidentiality duty or unauthorised copying) is infringement. §12: A person who unlawfully infringes intentionally or negligently is liable for damages; the claim lapses two years after the claimant learns of it or ten years after the act. §13 II: For intentional infringement, the court may award more than the assessed damages, but not more than three times the proven damages. §13-1: Criminal liability of up to five years' imprisonment or short-term detention, with an optional fine.
- failure_mode: If drawings and processes have no confidentiality agreement, no markings and are open to anyone, they may not meet the "reasonable confidentiality measures" test and lose legal protection.
- source: Trade Secrets Act (amended 109-01-15, i.e. 2020-01-15) · official_check: 2026-12-11 (§10 I and §13 I checked against a summary)

### TW-08 · Who owns patents from commissioned development?
- provision: Patent Act (專利法) §7 III: Where one party funds and engages another to carry out research and development, the right to apply for and own the patent is decided by their contract; if the contract is silent, it belongs to the inventor or creator, but the funding party may practise the invention, utility model or design.
- failure_mode: In ODM development with no agreement, ownership defaults to the party that actually did the development (you), and the customer may only practise it. Customer contracts usually change this default.
- source: Patent Act (amended 111-05-04, i.e. 2022-05-04) · official_check: 2026-12-11

### TW-329 · Who owns copyright in drawings and designs?
- provision: Copyright Act (著作權法) §11: For a work made by an employee in the course of employment, the employee is the author and the economic rights belong to the employer, unless the contract provides otherwise. §12: For a work made by a person engaged and paid by another, the engaged person is the author; if ownership of the economic rights is not agreed, it belongs to the engaged person, and the paying party may use the work.
- failure_mode: For drawings made by an outside design firm, without an agreement the economic rights belong to the outside firm.
- source: Copyright Act (amended 111-06-15, i.e. 2022-06-15) · official_check: 2026-12-11

## Product liability

### TW-330 · Who is liable when a product injures someone?
- provision: Consumer Protection Act (消費者保護法) §7: A business that designs, produces or manufactures goods must ensure that, when the goods enter the market, they meet the safety that can reasonably be expected under the technical or professional standards of the time; if it breaches this and causes damage to consumers or third parties, it is jointly liable for damages, but if it can prove it was not at fault, the court may reduce its liability. §8: Distributors are jointly liable with manufacturers, unless they exercised due care; a business that modifies or repackages goods is deemed a business under §7. §9: A business that imports goods is deemed the designer, producer or manufacturer of those goods. §10: Where facts are sufficient to show that goods may endanger consumers' safety and health, they must be recalled immediately.
- failure_mode: When parts or contract-manufactured products reach the consumer market, you may be a "producer or manufacturer" under §7 and carry near strict, joint liability to consumers, which a contract cannot exclude as against consumers. **The Consumer Protection Act itself has no express rule that "the party whose brand is on the product is deemed the manufacturer"** (none found at the time of writing); a brand owner's liability depends on its actual role [VERIFY: case law and court practice]. §4 of the Enforcement Rules of the Consumer Protection Act defines "goods" to include semi-finished products, raw materials and components.
- source: Consumer Protection Act (amended 104-06-17, i.e. 2015-06-17), Enforcement Rules · official_check: 2026-12-11

## Labour and occupational safety

### TW-331 · What am I liable for when outside contractors work on my premises?
- provision: Occupational Safety and Health Act (職業安全衛生法) §25: Where a business contracts out part of its business, the contractor bears the employer's responsibilities for the contracted part; the original business remains jointly liable with the contractor for occupational accident compensation, and is jointly liable for damages where its breach of the rules causes an occupational accident to the contractor's workers. §26: When contracting out, the business must carry out a risk assessment of the contracted work in advance, tell the contractor the results (the work environment, hazards, and the safety and health equipment and measures to be taken), and make the contractor actually follow them during the contract; it must also give advance notice when renting out or lending a workplace or equipment. §27: Where it works jointly with the contractor's workers, it must set up a coordination organisation and appoint a workplace supervisor, coordinate and adjust the work, carry out patrols, help with training, and control the entry of machinery, equipment, tools and people.
- failure_mode: Without an advance risk assessment and briefing, and without a coordination organisation, you may be jointly liable when a contractor's worker is injured. **This Act was amended on 114-12-19 (2025-12-19), effective 115-07-01 (2026-07-01)**, so older contractor management documents (for example, the 2015 (ROC year 104) technical guidelines) may no longer be sufficient.
- source: Occupational Safety and Health Act (amended 114-12-19) · official_check: 2026-12-11

### TW-332 · Is the original business liable for occupational accident compensation to a contractor's workers?
- provision: Labor Standards Act (勞動基準法) §62 I: Where a business contracts out its business, including through sub-contracting, the contractor and any intermediate contractor are each jointly liable with the final contractor for occupational accident compensation to the workers used on their part of the work. §63: Where the contractor's workplace is within the original business's workplace, or is provided by it, the original business must make sure the contractor's working conditions comply with the law; where a breach of occupational safety rules causes an occupational accident to the contractor's workers, it is jointly liable with the contractor for compensation.
- failure_mode: If a worker doing construction in your plant has an occupational accident, you may be jointly liable for compensation.
- source: Labor Standards Act (amended 113-07-31, i.e. 2024-07-31) · official_check: 2026-12-11 (§62 checked for paragraph I only)

### TW-12 · Could individual contractors or piece-rate workers be treated as employees?
- provision: Ministry of Labor "Guidelines for Determining Employment Contracts" (勞動契約認定指導原則) (108-11-19, i.e. 2019-11-19): Decided by weighing personal, economic and organisational subordination together, regardless of what the contract is called; a 25-item checklist is attached, and the more items are met, the closer it is to an employment contract.
- failure_mode: If it is called a contract for work but is really employment, you have to make up labour and health insurance, labour pension contributions and overtime pay, and occupational accidents are compensated under the Labor Standards Act.
- source: Ministry of Labor · official_check: 2026-12-11

## Environment

### TW-334 · If I hand waste to a removal operator, who is liable when something goes wrong?
- provision: Waste Disposal Act (廢棄物清理法) §28 I item 3 sub-item 1: A business may entrust the removal and treatment of its waste to a public or private waste removal and treatment organisation permitted by the competent authority to remove and treat that kind of waste. §30 I: A business that entrusts the clearance of its waste is jointly responsible with the entrusted party for clearing that waste; where the entrusted party does not clear it properly and the entrusting business did not exercise due care, the entrusting business is jointly responsible with it for clearance and environmental remediation. §71: The competent authority may order the business, the entrusted party and others responsible to clear the waste within a set time. Ministry of Environment "Rules for Determining the Duty of Due Care in Entrusted Waste Clearance by Businesses" (事業委託清理之相當注意義務認定準則) art. 2: The entrustment contract must confirm the entrusted party's clearance qualifications and state that the entrusted party must provide written proof of proper clearance once it is done, among other things.
- failure_mode: If the removal operator dumps waste illegally, you may have to pay for clearance and environmental remediation. **This Act was amended on 115-07-15 (2026-07-15)**, so article numbers cited in older documents (for example, citing §71 as the basis for joint liability) may no longer be correct. Have someone check the wording of the first sentence of §30 I by hand once more [VERIFY].
- source: Waste Disposal Act (amended 115-07-15), Rules for Determining the Duty of Due Care in Entrusted Waste Clearance by Businesses (amended 110-02-23, i.e. 2021-02-23) · official_check: 2026-12-11

## Export controls

### TW-335 · Which goods need a permit to export?
- provision: Foreign Trade Act (貿易法) §13 I: Strategic high-tech commodities may not be exported without a permit; where an import certificate has been issued, the importer may not be changed and the goods may not be re-routed to a third country or region without a permit; the use and end user must be truthfully declared and may not be changed without a permit. §13 II: Specified strategic high-tech commodities bound for controlled regions may not transit or be transshipped through ROC ports without a permit.
- failure_mode: Machine tools, electronic components and certain materials may be controlled goods; breaches carry criminal and administrative liability, and no contract can fix that.
- source: Foreign Trade Act (pcode J0090004, amended 108-12-25, i.e. 2019-12-25) · official_check: 2026-12-11 (§13 III–VI checked against a summary)

## Stamp tax

### TW-20 · Which manufacturing contracts need stamp tax?
- provision: Stamp Tax Act (印花稅法) §5: Taxable documents include receipts for money, contracts for the sale of movable property, contracts for work ("such as contracts for all kinds of construction, contracts for printing, and contracts for processing on commission"), and contracts for conditional sale, transfer and partition of real property. §7: Contracts for work, 1‰ of the amount per document; contracts for the sale of movable property, a fixed amount per document (the Ministry of Finance tax portal states NT$12); receipts for money, 4‰ of the amount. §1: Documents made within the territory of the Republic of China are taxed under this Act.
- failure_mode: Paper contracts for work, such as subcontract processing and equipment installation, need stamps at 1‰ of the amount; missing stamps lead to back tax and fines. **Unresolved: no general Ministry of Finance ruling was found on whether a contract signed only electronically, with no paper document, needs stamps**; what was found is Ministry of Finance order 台財稅字第10404573930號 (Tai-Cai-Shui order No. 10404573930) of 104-07-09 (2015-07-09), which treats government procurement e-contracts signed with electronic signatures as documents made within the territory, to be taxed or exempted under the law. Have an accountant confirm before relying on e-signing to avoid stamp tax [VERIFY]. The saas-tw pack's TW-20 carries the same note.
- source: Stamp Tax Act (pcode G0340091, amended 91-05-15, i.e. 2002-05-15); Ministry of Finance tax portal stamp tax savings handbook (印花稅節稅手冊) (updated 115-08-26, i.e. 2026-08-26) · official_check: 2026-12-11

> **Jurisdiction swap:** Stamp duty on contracts is jurisdiction-specific; outside Taiwan, check whether any document duty applies under local law.

## Competition law

### TW-337 · Does the Fair Trade Act reach a large customer's abuse of its position?
- provision: Fair Trade Act (公平交易法) §25: A business may not engage in other deceptive or clearly unfair conduct that can affect trading order. Fair Trade Commission "Principles for Handling Cases under Article 25 of the Fair Trade Act" (對於公平交易法第二十五條案件之處理原則) point 7(4): Where the trading counterparty has no sufficient and reasonably available possibility of turning elsewhere, dependency exists, and the business may not abuse its relative market advantage.
- failure_mode: In theory you can file a complaint; in practice you must prove dependency and abuse, and a complaint won't get you any money. Treat it as a public standard to raise in negotiation, not as a remedy.
- source: Fair Trade Act (amended 106-06-14, i.e. 2017-06-14); Fair Trade Commission handling principles (amended 106-01-13, i.e. 2017-01-13) · official_check: 2026-12-11

## Governing law, jurisdiction and electronic signatures

### TW-338 · Can the governing law and court be freely chosen?
- provision: Act Governing the Choice of Law in Civil Matters Involving Foreign Elements (涉外民事法律適用法) §20 I: The formation and effect of obligations arising from a juristic act are governed by the law the parties intend. Code of Civil Procedure (民事訴訟法) §24: The parties may agree on the court of first instance, but only for disputes arising from a particular legal relationship; the agreement must be evidenced in writing.
- failure_mode: A jurisdiction agreement must be in writing; if foreign law is chosen as the governing law, none of the sources in this pack apply.
- source: Act Governing the Choice of Law in Civil Matters Involving Foreign Elements (amended 99-05-26, i.e. 2010-05-26), Code of Civil Procedure · official_check: 2026-12-11

### TW-19 · Are electronic signatures valid?
- provision: Electronic Signatures Act (電子簽章法): Where the law requires writing or a signature, an electronic document or electronic signature may in principle be used [VERIFY: article numbers and exclusions after the 2024 amendment].
- failure_mode: For documents excluded by law, an electronic signature may not satisfy the legal formality.
- source: Electronic Signatures Act · official_check: [VERIFY]

---

## Items to check again before use

- [ ] Case law and court practice for TW-303, TW-02, TW-314 and TW-330
- [ ] TW-334: the wording of the first sentence of Waste Disposal Act §30 I
- [ ] TW-20: stamp tax on electronic contracts
- [ ] TW-19: Electronic Signatures Act
- [ ] Check each Civil Code article again against the Laws & Regulations Database (this round was checked against the Ministry of Justice Laws and Regulations Retrieving System)

*Drafted by AI. Not legal advice.*
