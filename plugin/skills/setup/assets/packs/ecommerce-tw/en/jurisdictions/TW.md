---
translation_of: zh-TW
code: TW
name: Republic of China (Taiwan)
scope: The Taiwan legal sources and competent-authority announcements cited by the ecommerce-tw template pack
pack: ecommerce-tw@0.1.0
language: en
written_by: Claude (AI)
verified_date: 2026-12-11
review_date: 2027-06-11
note: >
  This file is a set of leads, not legal advice. The official_check field shows how far each row has been checked:
  "checked <date>" = the provision or announcement page was read on an official or Executive Yuan website;
  "partial" = the announcement page or an official summary was read, but the original text was not read in full, word for word;
  "pending" = written from the author's understanding of current law; check it against the Laws & Regulations Database (全國法規資料庫) before use;
  "[VERIFY]" = the author is not confident of the content itself, or the content may have changed; check these first.
  At the time of writing the Laws & Regulations Database could not be reached directly, so some provisions were read through the Executive Yuan website and archived pages.
---

# Taiwan legal sources (ecommerce-tw)

Format of each row: question · provision or practice · **what happens when it fails** · source · check status.

---

## 1. Templates and mandatory provisions announced by the competent authorities (the backbone of this pack)

| Announcement | Issuing authority | Dates | Where this pack uses it | Check |
|---|---|---|---|---|
| Mandatory and Prohibited Provisions for Standard-Form Online Retail Contracts (零售業等網路交易定型化契約應記載及不得記載事項) | Announced by the Ministry of Economic Affairs (經濟部, MOEA); under the Ministry of Digital Affairs (數位發展部, MODA) since 2022-08-27 | Announced 2010-06-21 by 經商字第09902412200號, effective 2011-01-01; point 5 amended 2016-07-15 by 經商字第10502418810號, effective 2016-10-01 | All of `consumer-terms-sell.md`, `privacy-notice.md`, S1 | partial (EC-07) |
| Guidelines on Reasonable Exceptions to the Right of Rescission in Distance Sales (通訊交易解除權合理例外情事適用準則) | Executive Yuan (行政院) (under Consumer Protection Act (消費者保護法) art. 19(2)) | Issued 2015-12-31, in force 2016-01-01 | CON-EXC-01 | checked 2026-12-11 (EC-04) |
| Mandatory and Prohibited Provisions for Standard-Form Gift Voucher Contracts for Goods (Services) in Retail and Other Industries (零售業等商品（服務）禮券定型化契約應記載及不得記載事項) | MOEA | Announced 2006-10-19 by 經商字第09502428980號; supplementary interpretation 2007-08-30 by 經商字第09602420380號 | CON-GIFT-01, S1 | partial; content of the provisions [VERIFY] (EC-15) |
| Mandatory and Prohibited Provisions for Standard-Form Third-Party Payment Service Contracts (第三方支付服務定型化契約應記載及不得記載事項) | Announced by MOEA, amended by MODA | Announced 2014-01-13 by 經商字第10202443920號, effective 2014-04-15; preamble and point 5 amended 2024-06-14 by 數授產經字第1130004067號 | PSP-LIC-01 (reference only: it governs the consumer who pays, not the merchant) | partial (EC-16) |
| Mandatory and Prohibited Provisions for Standard-Form Contracts for the Business of Electronic Payment Institutions (電子支付機構業務定型化契約應記載及不得記載事項) | Financial Supervisory Commission (金管會, FSC) | Announced 2015-04-27; amended 2018-09-20 and 2022-01-04 (the latter in force 2022-07-01) | PSP-LIC-01, CON-GIFT-01 | partial (EC-17) |
| Draft amendment to the online retail mandatory provisions (網路交易應記載事項修正草案) (banning pre-ticked consent to auto-renewal charges) | MODA | Consultation meetings late 2025, pre-announced; expected to go to the Executive Yuan in mid-2026 | CON-SUB-01 | news reports; [VERIFY] whether it has been announced and is in force (EC-08) |
| Regulations on Security Maintenance and Management of Personal Data Files for Digital Economy-Related Industries (數位經濟相關產業個人資料檔案安全維護管理辦法) | MODA | Issued 2023-10-12 | PRV-SEC-01 | news reports; provisions [VERIFY] (EC-21) |

**Types for which no announced template from a competent authority was found:** platform terms for sellers, merchant-side logistics and warehousing contracts, influencer and sponsored-post contracts, supplier purchasing and contract-manufacturing contracts. The playbooks for these are drafted independently on the basis of the Civil Code and related laws.

---

## 2. Consumer Protection Act

### EC-01 · What is a distance sale? What information must be provided?
- provision: Consumer Protection Act art. 2(10): a contract concluded between a consumer and a business operator via the internet or similar means, where the consumer cannot inspect the goods or services. Art. 18: when contracting by distance sale, the statutory information must be set out in writing, in clear and easily understood wording, and provided to the consumer.
- failure_mode: If the information is not provided, the seven-day cancellation period only starts running once it is provided (art. 19; details pending).
- source: Consumer Protection Act (last amended 2015-06-17) · official_check: checked 2026-12-11 (art. 2(10), first sentence of art. 18)

### EC-02 · Seven-day cancellation right
- provision: Consumer Protection Act art. 19(1): a consumer in a distance sale may cancel the contract within seven days of receiving the goods or the service, by returning the goods or by written notice, without giving any reason and without bearing any cost or consideration; unless a reasonable exception applies.
- failure_mode: Terms that restrict the cancellation right are void to that extent; breaching the announced prohibited provisions can lead to an order to correct within a deadline and a fine (EC-09).
- source: Consumer Protection Act · official_check: checked 2026-12-11 (main text of para. 1); the other paragraphs of art. 19 pending

### EC-03 · Deadlines for collecting goods and refunding
- provision: Consumer Protection Act art. 19-2(1): where the consumer cancels by written notice, unless individually negotiated otherwise, the business operator must collect the goods at the place of original delivery or at an agreed place within 15 days from the day after receiving the notice. Para. 2: the business operator must return the consideration paid within 15 days from the day after collecting the goods, receiving the returned goods, or receiving notice cancelling the service contract.
- failure_mode: Delayed refunds are a common ground for complaints and penalties.
- source: Consumer Protection Act · official_check: para. 1 checked 2026-12-11; para. 2 pending

### EC-04 · Which goods can be excluded from the seven-day cancellation right?
- provision: Guidelines on Reasonable Exceptions to the Right of Rescission in Distance Sales art. 2: where the business operator has informed the consumer, the following goods or services are excluded from the cancellation right: (1) goods that are perishable, have a short shelf life, or are about to expire at the time of cancellation; (2) customised items made at the consumer's request; (3) newspapers, periodicals or magazines; (4) audio-visual products or computer software unsealed by the consumer; (5) digital content not provided on a tangible medium, or online services that are complete once provided, where provided with the consumer's prior consent; (6) personal hygiene products that have been unsealed; (7) international air passenger transport services. Art. 3: where announced mandatory provisions already exist, their provisions on cancelling the contract apply.
- failure_mode: If it is not in one of the seven categories, or the consumer was not told in advance, the cancellation right cannot be excluded.
- source: Guidelines on Reasonable Exceptions to the Right of Rescission in Distance Sales · official_check: checked 2026-12-11

### EC-05 · Does unsealing to inspect extinguish the cancellation right?
- provision: Enforcement Rules of the Consumer Protection Act (消費者保護法施行細則) art. 17: where goods received by the consumer are damaged, lost or altered because inspection required it, or for reasons not attributable to the consumer, the cancellation right is not extinguished.
- failure_mode: Refusing every return on the ground that the item "has been opened" may be unlawful.
- source: Enforcement Rules of the Consumer Protection Act · official_check: pending

### EC-06 · Effect of standard-form terms
- provision: Consumer Protection Act art. 11 (equality and reciprocity; where there is doubt, terms are interpreted in the consumer's favour), art. 12 (terms that violate good faith and are grossly unfair to consumers are void), art. 17 (the competent authority may announce mandatory or prohibited provisions; terms that breach the announcement are void; mandatory provisions that are not written in still form part of the contract).
- failure_mode: The term is void, and the law or the announced provisions apply instead.
- source: Consumer Protection Act · official_check: arts. 11 and 12 and art. 17(1) checked 2026-12-11; art. 17(4) and (5) as cited in secondary sources, pending

### EC-07 · Mandatory and Prohibited Provisions for Standard-Form Online Retail Contracts
- provision: See the table in section 1 and the comparison table in `consumer-terms-sell.md`. Point 5 (confirmation mechanism), original text: "Before the consumer concludes the contract, the business operator shall provide a mechanism for confirming the type, quantity and price of the goods and other important matters, and after the contract is formed, shall faithfully perform the contract." (「企業經營者應於消費者訂立契約前，提供商品之種類、數量、價格及其他重要事項之確認機制，並應於契約成立後，確實履行契約。」)
- failure_mode: Mandatory provisions count even if not written in; prohibited provisions are void if written in; the authority can order correction within a deadline and impose a fine for each violation.
- source: Executive Yuan website announcement page and annex; web page of the Consumer Protection Committee (行政院消保處, CPC) · official_check: partial (the original text of point 5 is as quoted on the CPC web page; the other points follow the summary in the annex and were not checked word for word)

### EC-08 · Draft amendment on auto-renewal charges
- provision: MODA plans to amend EC-07 to add prohibited provisions: no terms that presume consent to auto-renewal charges or that allow charging without notice; important terms must be disclosed before consent and ticked separately, and cancelling must be as easy as signing up.
- failure_mode: Once in force, pre-ticked consent terms are void and can be penalised.
- source: news reports (2026) · official_check: [VERIFY] whether it has been announced, and the effective date

### EC-09 · Penalties for breaching an announcement
- provision: Consumer Protection Act art. 56-1: using a standard-form contract that breaches mandatory or prohibited provisions announced by the competent authority under art. 17, and failing to correct it by the deadline after being ordered to, is fined NT$30,000 to NT$300,000; failing to correct it after a further order to correct within a deadline leads to heavier fines, imposed for each violation.
- failure_mode: Fines can accumulate for each violation.
- source: Consumer Protection Act · official_check: first part checked 2026-12-11; amount of the heavier fine pending

### EC-10 · Liability for advertising
- provision: Consumer Protection Act art. 22: business operators must ensure that the content of their advertising is true, and their obligations to consumers may not be lower than the content of the advertisement. Art. 23: a media operator that knew or could have known that the advertisement did not match the facts is jointly liable with the business operator.
- failure_mode: Whatever the product page says is what we have to deliver.
- source: Consumer Protection Act · official_check: checked 2026-12-11

### EC-11 · Jurisdiction over consumer lawsuits
- provision: Consumer Protection Act art. 47: consumer lawsuits may be heard by the court of the place where the consumer relationship arose. Code of Civil Procedure (民事訴訟法) art. 436-9: in small-claims matters where one party is a juridical person or a merchant, an agreement on the place of performance or on the competent court made in terms prepared in advance for use in similar contracts does not apply (gist).
- failure_mode: Agreeing only on the court where we are located, and excluding the consumer's courts, breaches point 8 of the prohibited provisions.
- source: Consumer Protection Act; Code of Civil Procedure · official_check: art. 47 checked 2026-12-11; Code of Civil Procedure art. 436-9 pending

### EC-12 · Deadline for handling complaints
- provision: Consumer Protection Act art. 43: when a consumer dispute arises between a consumer and a business operator over goods or services, the consumer may complain to the business operator, a consumer protection group or a consumer service centre; the business operator must handle the consumer's complaint properly within 15 days of the date of the complaint.
- failure_mode: If it is not handled properly, the consumer may complain to the consumer ombudsman of the special municipality, county or city and apply for mediation.
- source: Consumer Protection Act · official_check: pending

### EC-13 · Product liability
- provision: Consumer Protection Act art. 7 (business operators that design, produce or manufacture goods must ensure the goods are safe; they are jointly liable for any resulting damage, but if they can prove they were not negligent, the court may reduce the damages), art. 8 (distributors are jointly liable, unless they can prove they exercised due care), art. 9 (business operators that import goods are deemed to be manufacturers).
- failure_mode: This cannot be excluded against consumers by terms; it can only be passed back up through the purchasing contract.
- source: Consumer Protection Act · official_check: pending

### EC-14 · Pricing errors
- provision: The CPC's position: under point 5 of the mandatory provisions, a business may not simply refuse to perform a contract that has been formed by citing a pricing error; whether this amounts to an abuse of rights or a breach of good faith (Civil Code (民法) art. 148) is for the court to decide case by case. Civil Code art. 88 (a person whose declaration of intent contains an error in its content may rescind it if they were not at fault) is also often cited.
- failure_mode: Cancelling everything under a blanket term is likely to be found to breach the announcement. A MOEA letter of 2019-06-04 (經商字第10802413070號) explained how the point 5 confirmation mechanism relates to the time a contract is formed; the author has not read the letter.
- source: CPC web page; Civil Code · official_check: partial (CPC web page and Civil Code art. 148 read; Civil Code art. 88 pending; 2019 letter [VERIFY])

---

## 3. Personal data

### EC-20 · Basic obligations under the Personal Data Protection Act (個人資料保護法, PDPA)
- provision: Art. 3 (data subjects' rights may not be waived in advance or restricted by agreement), art. 4 (an entrusted party is deemed to be the entrusting agency), art. 8 (what must be disclosed at collection), art. 11 (data must be deleted when the purpose ceases to exist), art. 12 (data subjects must be notified of a breach), art. 13 (enquiries, review and copies within 15 days; correction, deletion and similar within 30 days; each may be extended once), art. 19 (lawful bases for collection and processing by non-government agencies), art. 20 (exceptions for use outside the specific purpose; where the data subject objects to marketing, it must stop; on first marketing, a way to object must be provided, at the business's cost), art. 21 (restrictions on international transfers), art. 27 (security measures).
- failure_mode: Incomplete notice, use without a lawful basis, and a lack of security measures can all be penalised; data subjects can claim damages.
- source: Personal Data Protection Act · official_check: pending (article numbers follow the author's understanding; check them against the version as amended in 2025)

### EC-21 · Regulations on Security Maintenance and Management of Personal Data Files for Digital Economy-Related Industries
- provision: Issued by MODA on 2023-10-12. Applies to digital economy industries such as online retail, third-party payment, and software and data processing; businesses with capital of NT$10 million or more, or holding 5,000 or more personal data records, must set up a security maintenance plan and review it every year; incidents that endanger normal operations or the rights of a large number of data subjects must be reported to MODA within 72 hours of discovery (where reported to the county or city competent authority, MODA must be copied).
- failure_mode: Failing to set up a plan or to report can be fined.
- source: news reports (Commercial Times (工商時報) 2023-12) · official_check: [VERIFY] follow the official text for the applicability thresholds, reporting recipient and fines

### EC-22 · Repealed old regulations
- provision: MOEA's "Regulations Governing the Security Maintenance Plan for Personal Data Files of Online Retail and Online Retail Service Platform Businesses and the Handling of Personal Data after Business Termination (網際網路零售業及網際網路零售服務平台業個人資料檔案安全維護計畫及業務終止後個人資料處理作業辦法)" were repealed on 2023-11-21.
- failure_mode: Many templates online still cite them; copying them cites the wrong legal source and the wrong reporting recipient.
- source: Laws & Regulations Database page · official_check: checked 2026-12-11

### EC-23 · 2025 PDPA amendment
- provision: Promulgated 2025-11-11. When a non-government agency has a personal data incident that reaches a certain threshold, it must report it to the Personal Data Protection Commission (個資會, PDPC), with the content, method and deadline set by subsidiary regulations; notice to data subjects may not be delayed on the ground that an investigation is still ongoing or that the business believes it did nothing unlawful; the effective date is set by the Executive Yuan. For six years after the PDPC is established, some industries remain supervised by their existing competent authorities.
- failure_mode: Once in force, the reporting recipient and deadline follow the new subsidiary regulations.
- source: Lee and Li Attorneys-at-Law (理律法律事務所) newsletter · official_check: partial; effective date [VERIFY]

---

## 4. Advertising, endorsement and marketing

### EC-30 · Fair Trade Act (公平交易法) art. 21
- provision: Para. 1: an enterprise may not make or use false or misleading representations or symbols, on goods or in advertising or by any other means that makes them known to the public, about matters relating to the goods that are capable of affecting trading decisions. Para. 5: an advertising endorser who knew or could have known that the endorsement was likely to mislead and still endorsed is jointly liable with the advertiser for damages; but an endorser who is not a well-known public figure, professional or institution is jointly liable only up to ten times the remuneration received from the advertiser. Para. 6: an advertising endorser is a person or institution, other than the advertiser, who reflects in an advertisement their opinion of, trust in, findings about, or personal experience of the goods or services. Art. 42: for a violation of art. 21, the enterprise may be ordered to stop or correct within a deadline and fined NT$50,000 to NT$25 million; if it fails to correct by the deadline, it is fined NT$100,000 to NT$50 million for each violation. Art. 25: other deceptive or obviously unfair conduct capable of affecting trading order.
- failure_mode: The advertiser is penalised; the influencer is jointly liable for damages. Whether platform terms such as lowest-price guarantees amount to a violation of art. 25 or other restraints of competition: the author found no specific decision, so this is listed as [VERIFY].
- source: Fair Trade Act (last amended 2017-06-14) · official_check: arts. 21, 42 and 25 checked 2026-12-11

### EC-31 · FTC principles on endorsement advertising and online advertising
- provision: The Fair Trade Commission's (公平會, FTC) "Explanation of the Regulation of Endorsement Advertising (對於薦證廣告之規範說明)", issued 2005-09-23; the "Principles for Handling Online Advertising Cases (對於網路廣告案件之處理原則)", as amended, cover influencers and livestreamers (those who sell goods themselves are treated as advertisers; those paid to endorse are endorsers).
- failure_mode: Not disclosing payment, unclear prize conditions, and limits on offers that are not stated are common grounds for penalties.
- source: Lee and Li Attorneys-at-Law newsletter; INSIDE report · official_check: [VERIFY] the latest versions and dates of both documents

### EC-32 · Multi-level marketing
- provision: Multi-Level Marketing Supervision Act (多層次傳銷管理法): where participants pay a certain consideration to obtain the right to promote and sell goods and to introduce others to join, and thereby obtain commissions, bonuses or other economic benefits, it is multi-level marketing; the enterprise must file with the competent authority (FTC) before it starts.
- failure_mode: Running it without filing can be penalised; if income comes mainly from introducing others to join, it may be unlawful, degenerated (變質) multi-level marketing.
- source: Multi-Level Marketing Supervision Act · official_check: pending (check the article numbers and elements against the original text)

### EC-33 · Claims for regulated product categories
- provision: Act Governing Food Safety and Sanitation (食品安全衛生管理法) art. 28 (food labelling, promotion or advertising may not be false, exaggerated or misleading, or claim medical efficacy); Cosmetic Hygiene and Safety Act (化粧品衛生安全管理法) art. 10 (similar restrictions); Health Food Control Act (健康食品管理法) (health-care effects may not be claimed without a permit); Medical Devices Act (醫療器材管理法) (advertising requires approval; the items that may be sold online are restricted).
- failure_mode: The relevant competent authority penalises the advertiser; fines are usually higher than for ordinary advertising.
- source: the respective Acts · official_check: pending

### EC-34 · Selling alcohol online
- provision: Tobacco and Alcohol Administration Act (菸酒管理法) art. 30(1): alcohol may not be sold or transferred through vending machines, mail order, electronic shopping or other means where the age of the buyer or transferee cannot be identified. Art. 55(1)(iii): violators are fined NT$10,000 to NT$50,000.
- failure_mode: An ordinary e-commerce business cannot sell alcohol directly to consumers online.
- source: Tobacco and Alcohol Administration Act (as cited by Law Encyclopedia (法律百科)) · official_check: partial; [VERIFY] whether the law has been amended to allow it

### EC-35 · Selling medical devices online
- provision: Ministry of Health and Welfare (衛福部) announcement 衛授食字第1061600625號 of 2017-03-16: licensed pharmaceutical dealers may sell Class I medical devices and the Class II items listed in the annex by distance sale, and must register the sales channel and disclose information such as the licence number.
- failure_mode: Items outside the scope of the announcement cannot be sold online.
- source: Taiwan Food and Drug Administration (食藥署) website · official_check: [VERIFY] since the Medical Devices Act came into force on 2021-05-01 there should be a new announcement; follow the current announcement

### EC-36 · List of goods banned or restricted from online sale
- provision: In 2026, MODA's Administration for Digital Industries (數位產業署), together with 21 agencies, compiled two lists: goods whose sale is prohibited by law (tobacco products, controlled drugs, counterfeit goods, guns, ammunition and knives, etc.); and goods that may only be sold with a permit (telecom-controlled radio-frequency devices, medicines, medical devices, fertilisers, etc.).
- failure_mode: Platforms take listings down based on the lists; selling prohibited goods may involve criminal liability (triggers an E condition).
- source: United Daily News (聯合報) report of 2026-05-03 · official_check: [VERIFY] the official lists

---

## 5. General contracts

### EC-40 · Basic rules of the Civil Code
- provision: Art. 153 (a contract is formed when the parties' declarations of intent agree; no writing or seal is needed); art. 222 (liability for intent or gross negligence may not be released in advance); art. 247-1 (grossly unfair standard-form terms are void, and this also applies between businesses); arts. 250 to 252 (liquidated damages; the court may reduce an excessive amount).
- failure_mode: LINE messages and clicking "I agree" may both form a contract; to the extent an exclusion clause covers intent or gross negligence, it is void.
- source: Civil Code · official_check: pending

### EC-41 · Carriage and warehousing
- provision: Civil Code art. 634 (the carrier is liable for loss of, damage to or delay of the goods, unless it can prove this was caused by force majeure, the nature of the goods, or the shipper's fault); art. 638 (damages are calculated by the value at the destination at the time delivery should have been made); art. 639 (for money, securities, jewellery or other valuables, the carrier is not liable if the shipper did not declare their nature and value); art. 623 (limitation period for claims); art. 613 onward (warehousing).
- failure_mode: If high-value goods are not declared, you may get no compensation if they are lost.
- source: Civil Code · official_check: pending

### EC-42 · Defects in a sale, and inspection and notice
- provision: Civil Code art. 354 (the seller's warranty against defects in the goods); art. 356 (the buyer must inspect promptly and give notice; failing to give notice is deemed acceptance, except for defects that cannot be discovered immediately); art. 365 (time limits for the right to cancel or to demand a price reduction).
- failure_mode: Without timely inspection and notice, you may lose your claims against the supplier.
- source: Civil Code · official_check: pending

### EC-43 · Copyright in commissioned content
- provision: Copyright Act (著作權法) art. 12: for a work completed by a person commissioned and paid by another, if no author is agreed, the commissioned person is the author; if ownership of the economic rights is not agreed, they belong to the commissioned person, but the commissioning party may use the work.
- failure_mode: For content you paid an influencer or designer to make, without an agreement the rights stay with them, and the scope of our use is open to dispute.
- source: Copyright Act · official_check: pending

### EC-44 · Company guarantees and loans
- provision: Company Act (公司法) art. 15 (restrictions on lending funds), art. 16 (a company may not act as a guarantor except where permitted by law or by its articles of incorporation).
- failure_mode: If these are breached, the responsible person bears the liability personally.
- source: Company Act · official_check: pending

### EC-45 · Governing law and jurisdiction
- provision: Act Governing the Choice of Law in Civil Matters Involving Foreign Elements (涉外民事法律適用法) art. 20 (the parties may agree on the governing law); Code of Civil Procedure art. 24 (agreed jurisdiction); Arbitration Act (仲裁法). Taiwan is not a party to the New York Convention; foreign arbitral awards are recognised under the Arbitration Act.
- failure_mode: If foreign law or foreign courts are agreed, the legal basis of this whole pack no longer applies.
- source: the respective Acts · official_check: pending

### EC-46 · Trade secrets
- provision: Trade Secrets Act (營業秘密法) art. 2: information that can be used in production, sales or operations, that is secret and has economic value, and for which the owner has taken reasonable steps to keep it secret.
- failure_mode: Without reasonable steps to keep it secret, it is not protected by the Trade Secrets Act.
- source: Trade Secrets Act · official_check: pending

---

## Pre-launch checklist

- [ ] Check the rows marked [VERIFY] against the official websites first
- [ ] For "pending" provisions, check the current text in the Laws & Regulations Database and change them to "checked <date>"
- [ ] Check EC-08 (auto-renewal) and EC-23 (PDPA effective date) once a quarter
