---
translation_of: zh-TW
file: playbook/privacy-notice
contract_type: Privacy notice and member data
posture: sell
decision_type: consumer.terms_change / legal.respond
pack: ecommerce-tw@0.1.0
language: en
public_model: Mandatory and Prohibited Provisions for Standard-Form Online Retail Contracts (零售業等網路交易定型化契約應記載及不得記載事項), mandatory point 11 and prohibited points 1 and 2 (EC-07)
written_by: Claude (AI)
---

# Playbook: Privacy notice and member data

An online shop holds more personal data than most small businesses: names, phone numbers, addresses, purchase history, and sometimes birthdays, body measurements and skin type. This playbook governs three things: **what the notice says, who the data may go to, and who must be notified when something goes wrong**.

**The regulator is changing hands.** The amendment to the Personal Data Protection Act (個人資料保護法, PDPA) promulgated on 11 November 2025 changes breach reporting for non-government entities so that it goes to the Personal Data Protection Commission (個資會, PDPC); the details will be set by subsidiary regulations, and the commencement date will be set by the Executive Yuan (行政院) (EC-23). Until then, online retailers are subject to the Regulations on Personal Data Security Maintenance and Management for Digital Economy Industries (數位經濟相關產業個資安全維護管理辦法), issued by the Ministry of Digital Affairs (數位發展部, MODA) on 12 October 2023 (EC-21). The old Ministry of Economic Affairs (經濟部, MOEA) personal data regulations for internet retailers (網際網路零售業個資辦法) were repealed on 21 November 2023 (EC-22), yet many templates online still cite them.

**Every row is `state: template`.**

---

### PRV-NOTE-01 · Notice contents
- dimension: COMP
- position: The privacy notice states: the company name, the purposes of collection, the categories of personal data, the period, area, recipients and manner of use, the data subject's rights and how to exercise them, and the effect on the data subject's interests of not providing the data. Link to it from the member registration page and the checkout page.
- fallback: —
- walk_away: Only "We protect your personal data in accordance with the law", without the items above.
- why: These are the notice items under PDPA art. 8; an incomplete notice leaves later use without a basis (EC-20).
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PRV-MKT-01 · Marketing use
- dimension: COMP
- position: Order data is used to fulfil the order; marketing by newsletter, text message, push notification and the like is based on the member's consent (a separate tick box). Every marketing message includes a free way to unsubscribe, and sending stops once the member unsubscribes.
- fallback: When sending information about similar products to existing customers, still provide a way to unsubscribe from the very first message.
- walk_away: Consent to marketing ticked by default at checkout; unsubscribing requires logging in or paying; messages keep coming after unsubscribing.
- why: PDPA art. 20: once the data subject refuses marketing, it must stop; the first time marketing is sent, the business must provide a way for the data subject to refuse and bear the cost of it (EC-20).
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PRV-VEND-01 · Outsourced processing (logistics, payment, cloud, customer service systems)
- dimension: COMP
- position: Logistics, payment, shop-building platforms and customer service systems "process our personal data on our behalf"; the contract states that they may use it only for our purposes, the security measures, limits on sub-processing, breach notification, and deletion or return when the contract ends.
- fallback: Where the other side only has standard terms, confirm that its published privacy and security documents cover the items above, and keep a copy.
- walk_away: The other side reserves the right to use our customer data for its own marketing or analytics. → R2
- why: When a processor handles personal data, the commissioning party (us) must supervise it appropriately, and responsibility stays with us (PDPA art. 4 and the Enforcement Rules (個人資料保護法施行細則), EC-20).
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PRV-SHARE-01 · Providing data to third parties (brand partnerships, influencers, cross-industry alliances)
- dimension: COMP
- position: Do not provide it. Where a joint campaign needs a list, we send the messages ourselves, or consumers sign up with the partner directly on the campaign page.
- fallback: Get individual, express consent that names the recipient and the purpose, and keep a record.
- walk_away: Handing the member list, or prize winners' full details, to a partner without consent. → R2
- why: Use beyond the original purpose of collection must fit an exception under PDPA art. 20, and the one most often used is the data subject's consent; the Mandatory and Prohibited Provisions for Standard-Form Online Retail Contracts also prohibit use beyond the purpose of the contract (prohibited 2).
- law: EC-20 · EC-07
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PRV-XB-01 · Cross-border transfer
- dimension: COMP
- position: List the countries where data is stored and to which it is transferred (cloud, overseas customer service, cross-border logistics); confirm that the competent authority has not restricted transfers to those places.
- fallback: —
- walk_away: Transferring to a place the company has not assessed. → R2
- why: The central competent authority for the industry may restrict international transfers (PDPA art. 21, EC-20).
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PRV-RIGHTS-01 · Data subject requests
- dimension: COMP
- position: Respond to requests to inquire, review or copy within 15 days, extendable by 15 days where necessary with notice; handle correction, supplementation, deletion and cessation of use within 30 days, extendable by 30 days where necessary with notice. Designate a single inbox for requests.
- fallback: —
- walk_away: Requiring data subjects to waive these rights; or requiring a paper letter to delete an account.
- why: The rights in PDPA art. 3 cannot be waived in advance (also prohibited point 1); the handling deadlines in art. 13 (EC-20).
- law: EC-20 · EC-07
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PRV-RET-01 · Retention and deletion
- dimension: TERM
- position: State the retention period for each category of data (orders and invoices kept as tax law requires; marketing lists until the person unsubscribes; member data until [FILL] months after the account is deleted), and delete when the period ends.
- fallback: —
- walk_away: "Kept permanently."
- why: Data must be deleted when the specific purpose no longer exists or the period has expired (PDPA art. 11, EC-20).
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PRV-SEC-01 · Security maintenance plan and breach reporting
- dimension: COMP
- position: Adopt a personal data security maintenance plan. When a breach happens: (1) establish the scope and stop the leak; (2) notify the affected data subjects by appropriate means; (3) where the major-incident threshold is met, report to the Ministry of Digital Affairs within 72 hours of discovery (if reporting to a city or county authority, copy the Ministry of Digital Affairs); (4) keep records. Once the new law takes effect, follow the PDPC's rules instead.
- fallback: —
- walk_away: Waiting until the investigation is finished before notifying; or not notifying because "we didn't break the law".
- why: PDPA art. 12 requires notice to data subjects; the digital economy industries personal data regulations require reporting within 72 hours (EC-21); the 2025 amendment states expressly that notice may not be delayed on the ground that an investigation is still under way (EC-23). A breach always triggers an E condition (`personal_data_breach`).
- law: EC-20 · EC-21 · EC-23
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PRV-TRK-01 · Tracking codes, cookies, ad pixels
- dimension: COMP
- position: The privacy notice lists the categories of tracking tools used and their purposes; provide a way to turn off marketing tracking.
- fallback: —
- walk_away: Uploading personally identifiable data (email, phone) to ad platforms for retargeting without processing it first. → R2
- why: Taiwan has no dedicated cookie law, but data that can identify a person is still personal data; uploading a list to an ad platform is usually "providing" data, not merely outsourcing its processing (EC-20).
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PRV-AI-01 · Putting customer data into AI tools
- dimension: COMP
- position: Use only AI tools the company has approved, whose contract states that our data will not be used to train models; remove names, phone numbers and addresses before pasting in customer service conversations.
- fallback: —
- walk_away: Exporting order or member data to an AI tool on a personal account. → R2
- why: Whether this is outsourced processing or providing data to a third party depends on the tool's terms; when unsure, it is R2.
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —
