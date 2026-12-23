---
translation_of: zh-TW
file: jurisdictions/TW
pack: trade-tw@0.1.0
code: TW
name: Republic of China (Taiwan) and cross-border trade rules
scope: The Taiwan legal sources cited by the trade-tw template pack, and the international rules a trading business needs to know
written_by: Claude (AI)
checked_against_official_text: partial
verified_date: 2026-12-11
review_date: 2027-06-11
note: >
  This file is a set of leads, not legal advice. Rows whose official_check is a date were checked on that
  date against the current text in the Laws & Regulations Database of the ROC (Taiwan); for rows marked pending,
  the original text could not be reached at the time of writing, and the content was compiled from the author's
  understanding of current law. Check each row before use, and change it to the date once checked.
---

# Taiwan legal sources and cross-border rules (trade-tw)

Format of each row: question · provision or rule · **what happens when it fails** · source · check status · whether it is a paid opinion (everything in this pack is `bought: no`).

**The "what happens when it fails" column** is what makes a row usable: it tells Sales what will happen if they don't pay attention to this rule.

**Check first:** all the Civil Code rows (TW-23, TW-100 to TW-103, TW-05, TW-01, TW-04, TW-105, TW-25, TW-26, TW-122, TW-127, TW-128). The Civil Code is the baseline most often relied on in trade contracts, yet this time its original text could not be reached for checking.

---

## Contract formation and terms

### TW-23 · What form does a contract need to be formed?
- provision: Civil Code §153: When the parties have mutually declared their intentions in agreement, whether expressly or impliedly, a contract is formed. An ordinary sale does not require writing or a seal to be formed.
- failure_mode: An "OK" in email, LINE or WeChat, or a PI countersigned and returned by the other side, may all form a contract; you find out afterwards that you have already agreed to a delivery date or price.
- source: Civil Code (民法) · official_check: pending · bought: no

### TW-100 · The PO the other side sends back changes our terms. What does that amount to?
- provision: Civil Code §160 II: An acceptance that extends, restricts or otherwise alters the offer is deemed a rejection of the original offer and the making of a new offer.
- failure_mode: PIs and POs go back and forth with conflicting terms; if the last document is impliedly accepted (for example by shipping), the other side's terms may become the contract.
- source: Civil Code (民法) · official_check: pending · bought: no

### TW-02 · Could our General Terms of Sale be held invalid?
- provision: Civil Code §247-1: Where a contract is made on terms that one party has prepared in advance for use in contracts of the same kind, any agreement that releases or reduces the liability of the party who prepared the terms, increases the other party's liability, makes the other party waive or restrict its rights, or the like, is void in that part if it is obviously unfair in the circumstances. For consumers, there are further rules on standard-form contracts in Consumer Protection Act §11 et seq.
- failure_mode: If overly one-sided General Terms of Sale are used with SME customers, individual clauses may be void; with consumers, exclusion clauses are even more likely to be void.
- source: Civil Code (民法); Consumer Protection Act (消費者保護法) · official_check: pending · bought: no

## Sale, defects and risk

### TW-101 · What is the seller liable for as to quality?
- provision: Civil Code §354: The seller of a thing warrants to the buyer that, when the risk passes to the buyer under Article 373, the thing is free of defects that destroy or reduce its value, its ordinary utility or the utility agreed in the contract, and warrants that it has the guaranteed quality. §359: rescission of the contract or reduction of the price; §360: where a guaranteed quality is lacking, damages for non-performance may be claimed.
- failure_mode: Where nothing is agreed, the statutory warranty against defects still applies; our liability to the buyer may be heavier than the supplier's liability to us.
- source: Civil Code (民法) · official_check: pending · bought: no

### TW-102 · How quickly must goods be inspected on receipt, and how quickly must notice be given? (the most common back-to-back gap)
- provision: Civil Code §356: The buyer shall promptly inspect the thing by the usual procedure according to its nature; on discovering a defect for which the seller is liable under the warranty, the buyer shall notify the seller immediately; if the buyer fails to give notice, it is deemed to have accepted the thing received, except for defects that could not be discovered by the usual inspection. §365: The right to rescind or to reduce the price is extinguished if not exercised within six months after notice, or once five years have passed from delivery of the thing.
- failure_mode: Our sales to overseas buyers are governed by the CISG (the buyer may give notice up to two years later, TW-117), while our purchases from Taiwan suppliers are governed by the Civil Code (inspect promptly, notify immediately, exercise the right within six months of notice). If the buyer raises a defect in month 18, we may already have no claim against the supplier.
- source: Civil Code (民法) · official_check: pending · bought: no

### TW-05 · What is the default scope of damages?
- provision: Civil Code §216: Unless otherwise provided by law or agreed in the contract, damages are limited to compensating the creditor for the loss suffered and the profits lost.
- failure_mode: Unless expressly excluded, lost profits (for example the buyer's resale profit or production line stoppage losses) are all within the scope of damages.
- source: Civil Code (民法) · official_check: pending · bought: no

### TW-103 · When do risk and ownership pass?
- provision: Civil Code §373: The benefit and risk of the object of a sale pass to the buyer from the time of delivery; §374: Where the buyer requests that the object be sent to a place other than the place of performance, the risk passes to the buyer from the time the seller delivers it to the carrier or the freight forwarder. Ownership of movables passes by delivery (§761).
- failure_mode: Incoterms deal only with risk, not ownership; without a retention of title clause, ownership may already have passed once the goods are delivered, even if we haven't been paid, and if the buyer goes bankrupt we are only a general unsecured creditor.
- source: Civil Code (民法) · official_check: pending · bought: no

### TW-01 · Can liability for intentional acts or gross negligence be excluded in advance?
- provision: Civil Code §222: Liability for intentional acts or gross negligence may not be released in advance.
- failure_mode: A liability cap or exclusion clause is void to the extent it covers intentional acts or gross negligence. A cap clause should expressly carve out these two cases.
- source: Civil Code (民法) · official_check: pending · bought: no

### TW-04 · What happens if liquidated damages are too high?
- provision: Civil Code §250 II: Unless otherwise agreed, liquidated damages are deemed to be the total amount of compensation for damage arising from non-performance; §252: Where the agreed amount of liquidated damages is excessively high, the court may reduce it to an appropriate amount.
- failure_mode: Excessive late-delivery liquidated damages may be reduced at the court's discretion, but by how much can't be predicted in advance; where they are agreed as punitive liquidated damages, the other side may also claim damages separately.
- source: Civil Code (民法) · official_check: pending · bought: no

### TW-09 · Can the company act as guarantor for a customer or an affiliate?
- provision: Company Act §16: Unless permitted to act as guarantor by other laws or by its articles of incorporation, a company may not act as a guarantor; in breach, the responsible person of the company is personally liable as guarantor.
- failure_mode: Where the articles don't allow it, a guarantee given by the company may have no effect against the company, and the responsible person who signed it is personally liable.
- source: Company Act (公司法) · official_check: pending · bought: no

## Importer product liability

### TW-104 · What is an importer liable for towards consumers in Taiwan?
- provision: Consumer Protection Act §7: Business operators engaged in designing, producing or manufacturing goods shall ensure that, when the goods are placed into circulation on the market, they meet the safety that can reasonably be expected under the technical or professional standards of the time; where a breach causes damage, they are jointly and severally liable for compensation, but where they can prove they were not negligent, the court may reduce their liability. §8: Business operators engaged in distribution are jointly and severally liable, with the business operators that design, produce or manufacture the goods, for damage caused by the goods (subject to a proviso). §9: Business operators that import goods or services are deemed to be the designer, producer or manufacturer of the goods or the provider of the services, and bear the manufacturer's liability under Article 7 of this Act.
- failure_mode: Once we import and sell to consumers in Taiwan, we are the "manufacturer" in law; the overseas factory isn't in Taiwan, so consumers will only come after us.
- source: Consumer Protection Act (消費者保護法) (amended 2015-06-17 / ROC 104-06-17) · official_check: 2026-12-11 · bought: no

### TW-105 · If we don't sell to consumers, is there no product liability?
- provision: Civil Code §191-1: A manufacturer of goods is liable for damage to others caused by the ordinary use or consumption of its goods (negligence presumed); an importer of goods bears the same liability as the manufacturer.
- failure_mode: Even in B2B, if the goods cause damage to a third party, the importer may still bear the same liability as the manufacturer.
- source: Civil Code (民法) · official_check: pending · bought: no

### TW-106 · Whose obligation is a recall?
- provision: Consumer Protection Act §10: Where a business operator has reliable evidence sufficient to believe that goods or services it provides may endanger consumers' safety and health, it shall immediately recall that batch of goods or stop providing the service.
- failure_mode: For the Taiwan market, the recall obligation and its costs fall on us first; unless cost sharing has been agreed with the overseas factory, they are our own cost.
- source: Consumer Protection Act (消費者保護法) (amended 2015-06-17 / ROC 104-06-17) · official_check: 2026-12-11 · bought: no

### TW-107 · Is inspection or a permit needed before import?
- provision: Commodity Inspection Act: Goods subject to inspection as announced by the BSMI may not be imported or sold in Taiwan unless they have passed inspection or completed verification registration. Some goods also need an import permit or specific documents under the International Trade Administration's "import regulations for commodities" or the rules of other competent authorities (for example food, drugs, chemicals, telecommunications equipment).
- failure_mode: You find out only when the goods reach port that they can't clear customs or can't be put on the market; the importer bears the cost of return or destruction; registrations obtained in our name become a dispute when we change distributors (DTK-TM-01).
- source: Commodity Inspection Act (商品檢驗法); import regulations for commodities (貨品輸入規定) · official_check: pending · bought: no

## Intellectual property and trade secrets

### TW-108 · If imported goods infringe, who is liable?
- provision: The Trademark Act, the Patent Act and the Copyright Act all list "importing" infringing goods as one of the acts of infringement (for example Trademark Act §68; under Patent Act §58, exploitation includes importing).
- failure_mode: If the overseas factory's products infringe a Taiwan trademark or patent, it is the importer that gets sued; Customs can detain the goods on the right holder's application.
- source: Trademark Act (商標法); Patent Act (專利法) · official_check: pending · bought: no

### TW-109 · Who owns the designs and moulds we pay a factory to make?
- provision: Copyright Act §12: For a work completed by a person engaged by another who pays for it, the person engaged is the author and holds the economic rights, unless the contract provides that the person paying is the author or that the economic rights belong to the person paying, in which case the contract governs. Moulds are movables; their ownership depends on the contract and on delivery (Civil Code §761).
- failure_mode: Without a written agreement, the rights in the design may stay with the factory, and a "mould fee" may be read as a development fee rather than the purchase of the moulds, so we can't get them back when we change factories.
- source: Copyright Act (著作權法); Civil Code (民法) · official_check: pending · bought: no

### TW-28 · Are customer lists and prices trade secrets?
- provision: Trade Secrets Act §2: A method, technique, process, formula, program, design or other information that can be used in production, sales or business is a trade secret if it is not known to persons generally involved with that type of information, has actual or potential economic value because of its secrecy, and its owner has taken reasonable measures to keep it secret.
- failure_mode: If the company itself takes no confidentiality measures, its customer and supplier lists may not be trade secrets even if they are taken; it can then only rely on contract (confidentiality, non-circumvention), and non-circumvention is hard to prove.
- source: Trade Secrets Act (營業秘密法); TIPO Trade Secret Protection Practice Handbook 3.0 (經濟部智慧財產局營業秘密保護實務教戰手冊 3.0) · official_check: pending · bought: no

## Export controls, sanctions and customs clearance

### TW-110 · What does exporting Strategic High-Tech Commodities require? What happens on a breach?
- provision: Foreign Trade Act §13: The categories and items of Strategic High-Tech Commodities, specified SHTC and the export control areas are announced by the competent authority; they may not be exported without a permit; on export or import, acts such as diverting them to a controlled area without a permit are prohibited. §27: Exporting to a controlled area without a permit, exporting to a controlled area under a permit but not in accordance with its terms, changing the use after import or diverting to a controlled area without a permit, and the like, are punishable by imprisonment of not more than five years or short-term detention, and/or a fine of not more than NT$3,000,000. §27-1 and §27-2 further provide administrative penalties for other violations, and also penalise the legal person.
- failure_mode: This is criminal liability, and both the legal person and its responsible person may be punished. "The customer said it was fine" is not a defence.
- source: Foreign Trade Act (貿易法) (amended 2019-12-25 / ROC 108-12-25; the text still says "Bureau of Foreign Trade") · official_check: 2026-12-11 · bought: no

### TW-111 · Can the government ban trade with certain countries? Do sanctions count as force majeure?
- provision: Foreign Trade Act §5: For reasons such as national security or performing obligations under international treaties or agreements, the competent authority may, after consulting the relevant agencies, submit to the Executive Yuan for approval a ban on or control of trade with specific countries or areas.
- failure_mode: Sanctions or an embargo may come in midway through performing a contract; if the contract doesn't list sanctions and export controls as force majeure or as grounds for termination, we may have to choose between "performing unlawfully" and "breaching the contract".
- source: Foreign Trade Act (貿易法) (amended 2019-12-25 / ROC 108-12-25) · official_check: 2026-12-11 · bought: no

### TW-112 · Can we trade with a designated sanctioned person?
- provision: Counter-Terrorism Financing Act §7: As a rule, no one may provide property or property interests to, or receive them from, a designated sanctioned individual, legal person or organisation, or manage or dispose of property for them (with exceptions and a permit procedure).
- failure_mode: If the counterparty is on a sanctions list, the transaction itself may be unlawful; the banks will also freeze the related funds.
- source: Counter-Terrorism Financing Act (資恐防制法) · official_check: pending · bought: no

### TW-113 · How are trade disputes handled? What can the government help with?
- provision: Foreign Trade Act §26: Exporters and importers should deal with trade disputes promptly in good faith, through mediation, arbitration or other means; the competent authority may accept trade disputes for conciliation.
- failure_mode: The International Trade Administration can help with contact and conciliation, but this isn't a ruling, and it doesn't interrupt the limitation period or arbitration deadlines. If you rely only on conciliation and miss a deadline, there's no way back.
- source: Foreign Trade Act (貿易法) (amended 2019-12-25 / ROC 108-12-25) · official_check: 2026-12-11 · bought: no

### TW-35 · What's different about selling to a government agency or state-owned enterprise?
- provision: The Government Procurement Act and the Public Construction Commission (PCC)'s "Model Contract for Procurement of Property": submitting a bid means accepting the tender documents and contract terms, which usually can't be changed after the award.
- failure_mode: If you don't compare the model's late-delivery liquidated damages, warranty retention, performance bond and acceptance procedure before bidding, and only find out after the award that the supplier can't cope, pulling out is very costly.
- source: Government Procurement Act (政府採購法); PCC Model Contract for Procurement of Property (工程會財物採購契約範本) (the page is marked ROC 95-10-18 / 2006-10-18, a date that looks out of date; check the latest version on the Government e-Procurement System) · official_check: pending · bought: no

### TW-114 · Who is liable for an incorrect customs declaration?
- provision: The Customs Anti-Smuggling Act provides penalties for false declaration of the name, quantity, weight, quality, value or specifications of goods and the like (for example §37); a false declaration of origin may also breach the Foreign Trade Act and the related rules of origin.
- failure_mode: It is the owner of the goods that is penalised, not the customs broker; an incorrect declaration of origin may also affect customs duties and anti-dumping duties in the importing country.
- source: Customs Anti-Smuggling Act (海關緝私條例); Foreign Trade Act (貿易法) · official_check: pending · bought: no

## Payment and limitation periods

### TW-25 · How long do we have to chase payment?
- provision: Civil Code §127 ⑧: Claims for the price of goods and products supplied by merchants, manufacturers and craftsmen are extinguished if not exercised for two years.
- failure_mode: If receivables are left unchased, after two years the other side can refuse to pay.
- source: Civil Code (民法) · official_check: pending · bought: no

### TW-26 · How is interest on late payment calculated?
- provision: Civil Code §203: Where interest is payable on a debt and the rate is neither agreed nor provided by law, the annual rate is five percent. §205: Where the agreed rate exceeds sixteen percent a year, the agreement is void as to the excess (amended 2021). §233: Where a debtor is in delay on a debt for the payment of money, the creditor may claim default interest at the statutory rate.
- failure_mode: If the contract says nothing, you can claim only 5% a year in default interest; any agreed rate above 16% a year is void as to the excess.
- source: Civil Code (民法) · official_check: pending · bought: no

### TW-130 · What rules govern a letter of credit?
- provision: ICC Uniform Customs and Practice for Documentary Credits (UCP 600, 2007): a letter of credit is independent of the sale contract (§4); banks deal with documents, not with goods (§5); compliance is examined on the face of the documents (§14). UCP 600 is not law; it applies only when the letter of credit states that it does.
- failure_mode: If the documents have a discrepancy, the bank can refuse to pay even if nothing at all is wrong with the goods; if the L/C terms require documents we can't obtain ourselves (a soft clause), that amounts to leaving it to the buyer to decide whether we get paid.
- source: ICC Publication No. 600 · official_check: n/a (not law; the terms of the letter of credit govern) · bought: no

### TW-131 · Can the risk of open-account credit be insured?
- provision: The Export-Import Bank of the Republic of China (Taiwan EXIM) and other institutions offer export credit insurance, covering buyer credit risk and political risk; coverage, limits and premium rates depend on the policy terms.
- failure_mode: Open-account credit with no insurance and no security means a total loss if the buyer defaults. Policies usually have notice and collection deadlines; miss them and the claim may not be paid.
- source: Export-Import Bank of the Republic of China (中國輸出入銀行) (product details not verified this time; rely on the bank's latest information) · official_check: pending · bought: no

## International sales: CISG and Incoterms

### TW-115 · Will the CISG apply to our contracts?
- provision: United Nations Convention on Contracts for the International Sale of Goods (CISG) Article 1: (a) both parties have their places of business in Contracting States; or (b) the rules of private international law lead to the application of the law of a Contracting State. Article 95 allows a Contracting State to declare that it will not be bound by (b). Article 6: the parties may exclude the application of the Convention. Taiwan is not a Contracting State (and cannot become one), so (a) will not be met because of Taiwan; but where the law of a Contracting State is chosen as the governing law (for example Japanese or German law), or the rules of private international law point to the law of such a country, the CISG may apply as part of that country's law.
- failure_mode: You think choosing "German law" means the German Civil Code, but it may actually mean the CISG; the CISG's notice periods and its fundamental-breach threshold for avoidance differ from Taiwan's Civil Code. Whether to exclude the CISG should be an explicit decision.
- source: CISG (1980); the current status of Contracting States and reservations could not be checked this time because the UNCITRAL page could not be reached · official_check: pending · bought: no

### TW-116 · The battle of the forms under the CISG
- provision: CISG Article 19: A reply to an offer that contains additions, limitations or other modifications is, as a rule, a rejection of the offer and constitutes a counter-offer; but if the additional or different terms do not materially alter the terms of the offer, it is still an acceptance unless the offeror objects in time. Changes to price, payment, quality and quantity, place and time of delivery, extent of liability, or the settlement of disputes are considered material alterations.
- failure_mode: Similar to Taiwan Civil Code §160; when a PI and a PO conflict, the terms of whichever document was last performed may prevail.
- source: CISG · official_check: pending · bought: no

### TW-117 · Inspection and notice periods under the CISG
- provision: CISG Article 38: The buyer must examine the goods within as short a period as is practicable; Article 39: The buyer loses the right to rely on a lack of conformity if it does not notify the seller within a reasonable time after it discovered or ought to have discovered it; and in any event it must give notice at the latest within two years from the date on which the goods were actually handed over to the buyer, unless this is inconsistent with a contractual period of guarantee.
- failure_mode: Our notice period towards overseas buyers can run up to two years, but towards Taiwan suppliers Civil Code §356's "inspect promptly, notify immediately" applies (TW-102); unless the two are aligned in the contracts, we bear the gap in between.
- source: CISG · official_check: pending · bought: no

### TW-118 · What do Incoterms 2020 cover, and what don't they cover?
- provision: ICC Incoterms® 2020: cover the place of delivery, the point at which risk passes, the allocation of freight and insurance costs, and export and import clearance obligations. Under CIF the seller need only insure on ICC (C) clauses; under CIP the seller must insure on ICC (A) clauses. Incoterms are not law; they apply only when the contract states them.
- failure_mode: You think FOB settles ownership or payment, but Incoterms don't deal with either; the minimum insurance under CIF may not be enough to cover the actual loss.
- source: ICC Incoterms® 2020 · official_check: n/a (not law; the terms of the contract govern) · bought: no

## Governing law, jurisdiction and enforcement

### TW-21 · Which country's law governs a cross-border contract?
- provision: Act Governing the Choice of Law in Civil Matters Involving Foreign Elements §20: The formation and effect of a juridical act giving rise to an obligation are governed by the law the parties intend to apply; where the parties have expressed no intention, or their express intention is invalid under the law chosen, the law with the closest connection applies. §7: Where the parties to a civil matter involving foreign elements evade mandatory or prohibitive provisions of ROC law, those mandatory or prohibitive provisions still apply.
- failure_mode: With no agreed governing law, the court decides which law has the "closest connection", and the outcome is hard to predict; choosing a foreign law doesn't exclude Taiwan's mandatory rules either (for example export controls).
- source: Act Governing the Choice of Law in Civil Matters Involving Foreign Elements (涉外民事法律適用法) (amended 2010-05-26 / ROC 99-05-26) · official_check: 2026-12-11 · bought: no

### TW-119 · Can an arbitral award be enforced?
- provision: Arbitration Act §47: An arbitral award made outside the territory of the Republic of China, or made under foreign law, is a foreign arbitral award; once a court has recognised it by ruling on application, it may serve as a writ of enforcement. §49: The court shall dismiss an application for recognition if the award is contrary to public order or good morals, or if under Taiwan law the subject matter of the dispute cannot be settled by arbitration; the court may dismiss it if the country where the award was made does not recognise Taiwan arbitral awards (reciprocity). §50: The other party may apply for dismissal on grounds such as the arbitration agreement being invalid, not having received proper notice, or the arbitral tribunal having been improperly constituted. Taiwan is not a party to the New York Convention.
- failure_mode: A foreign arbitral award must first be recognised by a court before it can be enforced in Taiwan; whether a Taiwan arbitral award can be enforced abroad depends on that country's law, and you can't assume it is the same as in New York Convention countries. Before choosing a seat of arbitration, first check whether the place where the other side's assets are recognises awards made at that seat.
- source: Arbitration Act (仲裁法) (amended 2015-12-02 / ROC 104-12-02) · official_check: 2026-12-11 · bought: no

### TW-120 · Can a foreign court judgment be enforced in Taiwan? Can a Taiwan judgment be enforced abroad?
- provision: Code of Civil Procedure §402: A final and binding judgment of a foreign court is not recognised where any of the following applies: the court lacked jurisdiction; the losing defendant did not appear and was not lawfully served; it is contrary to public order or good morals; there is no mutual recognition.
- failure_mode: A judgment won in Taiwan may not be enforceable in the other side's country, and vice versa. This is the main reason most trade contracts choose arbitration.
- source: Code of Civil Procedure (民事訴訟法) · official_check: pending · bought: no

### TW-121 · What if the other side is in mainland China or Hong Kong?
- provision: Act Governing Relations between the People of the Taiwan Area and the Mainland Area §74: A final and binding civil judgment or civil arbitral award made in the Mainland Area that is not contrary to the public order or good morals of the Taiwan Area may be recognised by a court ruling on application; this applies only where judgments or awards made in the Taiwan Area can be recognised in the Mainland Area on application. For Hong Kong and Macau, under Act Governing Relations with Hong Kong and Macau §42, Code of Civil Procedure §402 and the relevant provisions of the Arbitration Act apply mutatis mutandis.
- failure_mode: Recognition and enforcement across the Strait come with extra conditions and practical obstacles; when the other side's assets are in mainland China, assess the enforceability of the chosen seat of arbitration (for example Hong Kong) first.
- source: Act Governing Relations between the People of the Taiwan Area and the Mainland Area (臺灣地區與大陸地區人民關係條例); Act Governing Relations with Hong Kong and Macau (香港澳門關係條例) · official_check: pending · bought: no

## Distribution and agency

### TW-122 · The legal relationship with an agent (commercial agent)
- provision: Civil Code §558 et seq. (commercial agents): §558 defines a commercial agent; §561: Where the agency has no fixed term, either party may terminate the contract at any time, but must give the other party three months' notice; a party that has to terminate for reasons not attributable to it may terminate without prior notice; §562: A commercial agent may not, without the permission of its principal's business, carry on business of the same kind as that it handles, for itself or for a third party. Taiwan law has no mandatory goodwill compensation on termination.
- failure_mode: An agency with no fixed term can be ended on three months' notice; but if the governing law is foreign law, there may be mandatory compensation (TW-124). A distribution (buy-sell) relationship is not a commercial agency and in principle is governed by the contract.
- source: Civil Code (民法) · official_check: pending · bought: no

### TW-123 · Can we set a distributor's resale price?
- provision: Fair Trade Act §19: An enterprise may not restrict its trading counterparties as to the price at which they resell the goods it supplies to third parties, or at which third parties resell them; unless there are justifiable reasons.
- failure_mode: Writing a minimum resale price into the contract, or using a supply stop to force a distributor to hold prices, may be penalised by the Fair Trade Commission.
- source: Fair Trade Act (公平交易法) (amended 2017-06-14 / ROC 106-06-14) · official_check: 2026-12-11 · bought: no

### TW-29 · Are exclusivity and territorial restrictions lawful?
- provision: Fair Trade Act §20: Conduct likely to restrain competition, including trading with a counterparty on condition of improperly restricting that counterparty's business activities (subparagraph 5). Whether it is unlawful is decided case by case, based on market position and the scope and duration of the restriction.
- failure_mode: A supplier with significant market position that restricts a distributor's territory or customers, or bars it from selling competing brands, may be imposing an unlawful vertical restraint. For small trading companies the risk is generally lower, but granting or accepting long-term, wide-ranging exclusivity should be assessed.
- source: Fair Trade Act (公平交易法) (amended 2017-06-14 / ROC 106-06-14) · official_check: 2026-12-11 · bought: no

### TW-124 · If we appoint an agent in the EU, do we have to pay compensation on termination?
- provision: EU Commercial Agents Directive (Council Directive 86/653/EEC) Article 17: When the agency ends, Member States shall ensure that the agent is entitled to an indemnity (up to about one year's average remuneration) or to compensation; Article 19: Before the contract expires, the parties may not agree to derogate from this to the detriment of the agent. Some countries in the Middle East and Latin America have similar or stronger protection.
- failure_mode: You think choosing Taiwan law and giving three months' notice ends it, but an EU Member State court may still apply its domestic mandatory rules and require compensation.
- source: Directive 86/653/EEC (not checked against the EUR-Lex original this time) · official_check: pending · bought: no

### TW-125 · Trademark licensing and parallel imports
- provision: Trademark Act §36 II: Where goods bearing a registered trademark have been traded and circulated in domestic or foreign markets by the trademark owner or with its consent, the trademark owner may not assert trademark rights over those goods (international exhaustion, except to prevent the goods from being altered or damaged after circulation, or for other justifiable reasons). §39: A trademark licence should be registered with the competent authority; without registration it cannot be asserted against third parties.
- failure_mode: Even an exclusive agency can't stop parallel imports of genuine goods; if the local trademark wasn't first registered in the brand owner's name, or the licence wasn't registered, there will be disputes when distributors change.
- source: Trademark Act (商標法) · official_check: pending · bought: no

## Carriage, freight forwarding and warehousing

### TW-126 · What is an ocean carrier liable for?
- provision: Maritime Act §56: Once the goods have been received by the person entitled to receive them, the carrier is presumed to have delivered the goods as described in the bill of lading, except where written notice of loss or damage was given before or at the time of taking delivery, a survey report was made after joint inspection, the damage was not apparent and written notice was given within three days after taking delivery, or a note was made on the delivery receipt; if no suit is brought within one year from the date of receipt, the carrier's liability is extinguished. §61: Any clause in a contract of carriage for goods in parcels, or in a bill of lading, that reduces or releases the carrier's liability for negligence or for failing to perform its obligations under this chapter has no effect. §69: lists the events for which the carrier is not liable (for example fault of the master or crew in navigating or managing the ship, perils of the sea, insufficient packing, inherent defects of the goods, etc.). §70 II: The carrier's liability for loss of, damage to or delay of goods is limited to 666.67 Special Drawing Rights (SDR) per package or 2 SDR per kilogram, whichever is higher, unless the shipper declared their nature and value before loading and this was entered in the bill of lading. §77, §78: Where the port of loading or discharge is a port of the Republic of China, there are special rules on the governing law and jurisdiction for the bill of lading.
- failure_mode: If you don't give written notice within three days and don't sue within one year, you lose your claim against the carrier; even when the carrier is liable, the compensation may be far below the value of the goods.
- source: Maritime Act (海商法) (amended 2009-07-08 / ROC 98-07-08) · official_check: 2026-12-11 · bought: no

### TW-127 · What is a freight forwarder liable for?
- provision: Civil Code §660 et seq. (freight forwarding): §661: A freight forwarder is liable for loss of, damage to or delay of the goods, unless it can prove that it was not negligent in receiving and keeping the goods, choosing the carrier, delivering at the destination, and other matters relating to the carriage; §662: To secure its remuneration and advances, a freight forwarder has a lien over the goods in proportion to what is necessary to obtain payment; §666: Claims for damages against a freight forwarder for loss of, damage to or delay of the goods are extinguished if not exercised within one year from when the goods were delivered or should have been delivered.
- failure_mode: The one-year limitation period is short; standard terms often extend the lien to all amounts owed (LOG-LIEN-01).
- source: Civil Code (民法) · official_check: pending · bought: no

### TW-128 · What is a warehouse liable for?
- provision: Civil Code §613 et seq. (warehousing): A warehouse operator stores and keeps goods for others for remuneration; except as otherwise provided in this section, the rules on deposit apply mutatis mutandis (§614).
- failure_mode: Warehouse operators' standard terms usually limit liability heavily; without our own inventory insurance, we bear the loss.
- source: Civil Code (民法) · official_check: pending · bought: no

### TW-129 · Cargo insurance clauses
- provision: The Institute Cargo Clauses (2009 edition) come in three forms, A, B and C, with coverage decreasing in that order; war risks and strikes risks are covered under separate additional clauses. These are standard terms of the insurance market, not law.
- failure_mode: If you insure only on (C) clauses, partial losses caused by theft, rain or collision may not be covered.
- source: Institute Cargo Clauses (A)(B)(C) 2009 · official_check: n/a (not law; the policy governs) · bought: no

---

## How to use this page

- In a review, the playbook's `law` field points to rows here; when answering Sales, use the "what happens when it fails" column.
- When you find a provision has been updated, or obtain a paid lawyer's opinion, rewrite that row, change `official_check` to the check date, and change `bought` to `yes` with the source.
- The rows on foreign law (TW-115 to TW-118, TW-124) are only reminders; when a transaction is governed by that country's law, verify separately.

---

*Drafted by AI. Not legal advice.*
