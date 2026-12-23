---
translation_of: zh-TW
file: playbook/kol-affiliate
contract_type: Influencers, sponsored posts, live-stream selling, affiliate marketing
posture: buy
decision_type: buy.kol / marketing.affiliate_program
pack: ecommerce-tw@0.1.0
language: en
public_model: No model contract. The rules come from article 21 of the Fair Trade Act (公平交易法) and the Fair Trade Commission's (公平會, FTC) principles on endorsement advertising and online advertising (EC-30, EC-31)
written_by: Claude (AI)
---

# Playbook: Influencers, sponsored posts, live-stream selling, affiliate marketing

The category of e-commerce contract with the highest volume, the lowest value and the least review. The risk is not in the amount but in the **content**: what an influencer says counts, legally, as our advertising.

- We are the **advertiser**: if an advertisement is false or misleading, the Fair Trade Commission (公平會, FTC) can impose a fine of NT$50,000 to NT$25 million (articles 21 and 42 of the Fair Trade Act (公平交易法), EC-30).
- The influencer is the **endorser**: an endorser who knew or should have known and endorsed anyway is jointly liable with us for damages; for one who is not a celebrity or a professional, liability is capped at ten times the fee (EC-30).
- When an influencer sells goods themselves or does live-stream selling, the influencer may also be treated as an advertiser.

**Every row is `state: template`.**

## Influencers, sponsored posts, live streams

### KOL-CLAIM-01 · Content review and claims
- dimension: COMP
- position: We provide a list of what may and may not be said; scripts and finished content are confirmed by us in writing before going live; the influencer may not add their own efficacy, therapeutic, comparative or data claims.
- fallback: Where a live stream cannot be reviewed in advance, provide the list beforehand and state in the contract the liability for breaching it.
- walk_away: Sponsored posts in regulated categories (food, cosmetics, health products, medical devices) going live without review. → S2, R5
- why: When a sentence is wrong, we are the ones fined.
- law: EC-30 · EC-33
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### KOL-DISC-01 · Disclosing that it is an advertisement
- dimension: COMP
- position: The contract requires the influencer to label the collaboration clearly and visibly (for example "Ad," "Collaboration," "Sponsored"), at the start of the content or in a prominent place.
- fallback: —
- walk_away: Asking the influencer to present it as an unprompted personal review without disclosing the collaboration. → S2
- why: A review that hides that it was paid for may be treated as a misleading representation (EC-31).
- law: EC-30 · EC-31
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### KOL-TRUE-01 · Actual use
- dimension: ETH
- position: The experience of use that the influencer describes must be genuine; an influencer who has not actually used the product may not recommend it as a user.
- fallback: —
- walk_away: Giving the influencer a script to pretend they have used it.
- why: The core of an endorsement is "I actually used it"; faking it is the most direct form of misleading.
- law: EC-30
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### KOL-IP-01 · Content licence
- dimension: IP
- position: The influencer licenses us to use the content for [FILL: 12] months on our website, platform product pages and in advertising (including editing, adding subtitles, and running ads through the influencer's account), at no extra charge.
- fallback: A licence only to repost on our website and social media; advertising use is charged separately.
- walk_away: We pay but can only view the content, not use it; or we must take it down permanently.
- why: Absent an agreement, copyright in principle belongs to the creator (article 12 of the Copyright Act (著作權法), EC-43); paying does not mean getting the right to use.
- law: EC-43
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### KOL-PAY-01 · Payment and delivery
- dimension: PAY
- position: [FILL: 30]% on signing, the balance once the content is live and complies with the list; if it does not go live as agreed or breaches the list, we may require changes or removal and withhold the balance.
- fallback: For small collaborations, pay in one lump sum after going live.
- walk_away: Full prepayment with no conditions for changes or refunds.
- why: The timing of payment is the only control we have.
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### KOL-TAX-01 · Payee and withholding
- dimension: PAY
- position: Confirm whether the payee is the influencer personally or an agency; when paying an individual, withhold and report as required (have an accountant confirm the income category and rate).
- fallback: —
- walk_away: Paying an individual without issuing any receipt or withholding.
- why: Liability for failing to withhold falls on the company that pays.
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### KOL-EXCL-01 · Competitor exclusivity
- dimension: TERM
- position: For [FILL: 30] days before and after the collaboration goes live, the influencer does not promote direct competitors.
- fallback: Limited to competitors in the same category and price range.
- walk_away: Requiring the influencer not to work with anyone in the industry for more than [FILL: 12] months, or committing that we will not work with other influencers. → R3
- why: Exclusivity for a reasonable period protects the investment; exclusivity that is too long or runs the other way is unnecessary.
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### KOL-MORAL-01 · Morals clause
- dimension: ETH
- position: If the influencer becomes involved in a major controversy, we may end the collaboration, stop using the content, and withhold unpaid amounts.
- fallback: —
- walk_away: —
- why: Damage to the brand cannot be made good with money; agreeing the exit in advance is better than arguing afterwards.
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### KOL-GIVE-01 · Giveaways and prize draws run by influencers
- dimension: COMP
- position: We provide the campaign rules (eligibility, number of winners, period, how prizes are claimed, tax), and the influencer announces them as given; where the influencer passes winners' details to us, they are used only to send the prizes.
- fallback: —
- walk_away: The terms say only "comment to enter" with nothing else; or the influencer hands commenters' details to us for marketing. → S2, R2
- why: Unclear prize conditions are a common type of FTC sanction; the draw list is also personal data (EC-30, EC-20).
- law: EC-30 · EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

## Affiliate marketing and referral commissions

### AFF-TIER-01 · One tier only
- dimension: COMP
- position: Commissions are based only on orders the referrer brings in personally, not on sales brought in by their downline.
- fallback: —
- walk_away: Referrers can recruit a downline and take a cut, or must buy products before becoming referrers. → S2
- why: A multi-level commission structure may amount to multi-level marketing, which must first be reported to the authority and comply with the Multi-Level Marketing Supervision Act (多層次傳銷管理法) (EC-32).
- law: EC-32
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### AFF-CLAW-01 · Clawback on returns
- dimension: REF
- position: Commissions are calculated only after the order has passed the seven-day cancellation period and any return has been processed.
- fallback: Pay commissions in advance and claw back returns from the next period.
- walk_away: Commission paid on order with no clawback.
- why: Consumers can return goods within seven days without giving a reason (EC-02).
- law: EC-02
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### AFF-CONDUCT-01 · How referrers promote
- dimension: ETH
- position: Referrers may not bid on our brand keywords, may not spam, may not make their own efficacy claims, and must disclose the referral relationship.
- fallback: —
- walk_away: —
- why: What referrers say may equally be treated as our advertising.
- law: EC-30
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —
