---
translation_of: zh-TW
file: policies/contract-request
pack: trade-tw@0.1.0
language: en
---

# Internal contract request and review process (trading company)

In one sentence: **anything that puts the company under an obligation, or lets goods or money leave the company, comes in through the same door and leaves the same kind of record.**

What sets a trading company apart from other companies is that its "contracts" often don't look like contracts: a PI, a confirmation email, an "OK" on LINE. So this process first defines **what has to be submitted for review**.

---

## 1. What has to be submitted and what doesn't

| Situation | Submit for review? |
|---|---|
| The first transaction with a new customer, supplier or distributor | **Yes**, and set up the customer master record at the same time: credit limit, screening result, and whether the General Terms of Sale have been signed and returned |
| Our own PI or sales confirmation, with our General Terms of Sale attached and not a word changed, within the credit limit, screening passed | No need to send it to the Legal Point Person; the Sales Manager approves under `matrix.md` |
| Repeat orders on already-approved terms (same customer, same terms, same product category) | No need to submit; but does every order need to be screened again? See "When to screen again" in `screening-checklist.md` |
| The other side sends its PO, general terms, quality agreement, distribution agreement or logistics terms | **Yes** |
| Any exclusivity, minimum purchase quantity, agency rights or commission | **Yes** |
| A change to payment terms (for example from letter of credit to open-account credit), or going over the credit limit | **Yes**, send to Finance under `credit.open_account` |
| Any change to a receiving bank account | **Yes**, confirm by call-back under PAY-BANK-01 in `payment-lc.md` |

## 2. Light process (fewer than 20 a month)

```
① Requester fills in the contract request form ──▶ ② Legal Point Person checks the three tables + screening ──▶ ③ Approver decides ──▶ ④ Seal / sign / issue the PI ──▶ ⑤ File + enter in the deadline register
```

| Step | Who | What | Output |
|---|---|---|---|
| ① Request | Sales, Purchasing | Fill in `policies/contract-request-form.md`, attaching an editable file and all of the other side's attachments; **attach the contract at the other end of the deal** (when selling to a customer, attach the supplier's terms, and vice versa) | Contract request form |
| ② Check the tables | Legal Point Person | In order: (a) Is the screening result clean? (b) Does it trigger `reserved.md`? (c) Which row and which amount band of `matrix.md`? (d) How does it differ from the playbook, and does the mirror line up? | One paragraph: who the approver is, what the differences are, the back-to-back gaps, whether any of E1–E7 is met |
| ③ Decide | The approver named in `matrix.md` | Decide each difference one by one; write each decision back to the playbook or to the acceptance record | Approval record |
| ④ Sign | Company Seal Keeper, documents officer | **No approval record, no seal, no PI, no letter of credit opened, no release instruction for the goods** | Signed version |
| ⑤ File | Legal Point Person | Store the final version; enter the payment due date, latest shipment date, letter of credit expiry date, renewal notice deadline and exclusivity performance review date in the deadline register | Contract index + deadline register |

**A trading company has four control points, not one:** the seal, issuing the PI, opening the letter of credit, and releasing the goods. Any one of them can stop an unapproved transaction. The most effective is **releasing the goods**: with no approval record or no payment received, the forwarder does not release the goods.

## 3. Full process (20–100 a month)

The same five steps, but at step ② `triage` computes the colour, and step ③ follows the gates of `review`.

| Colour | Meaning | Who handles it | Suggested turnaround |
|---|---|---|---|
| GREEN | Within authority, on our terms, screening clean, an `approved` position on every material dimension | The approver decides directly | [FILL: 1 business day] |
| YELLOW | Deviations, but no reserved matter triggered | Legal Point Person + approver | [FILL: 3 business days] |
| RED (unconfigured) | Settings are missing, the system can't decide | The Legal Point Person fills in the settings first | — |
| RED (substantive) | A reserved matter is triggered, a screening hit, or beyond authority | General Manager; outside counsel when any of E1–E7 is met | [FILL: from 5 business days] |

**Cold start:** early on, most contracts will be RED, because the playbook is still all `template`. Every decision written back means one less RED on the next contract of the same kind.

## 4. When a trade dispute arises

1. **First preserve the evidence and the deadlines**: for cargo damage, give the carrier written notice within three days of receipt (Maritime Act §56); for quality defects, give written notice within the notice period in the contract or under the CISG; save all correspondence, messages and documents to the room.
2. **Don't stop payment or make deductions first**, unless the contract provides for it; ask the Legal Point Person first. Deducting on our own may make us the party in breach.
3. **Foreign Trade Act §26**: exporters and importers should deal with trade disputes promptly, in good faith, through mediation, arbitration or other means; the International Trade Administration, Ministry of Economic Affairs (formerly Bureau of Foreign Trade) handles coordination of trade disputes and can help contact the other side. This is coordination, not a ruling; it is useful, but it does not replace the deadlines for arbitration or litigation.
4. If the amount is above `amount_above` in `escalation.toml`, or you receive a lawyer's letter, a notice of arbitration or court papers, bring in outside counsel under E4.

## 5. The four questions requesters ask most

**"The customer needs the PI tomorrow. Can we send it first and do the paperwork later?"** Our PI, our terms, within the credit limit, screening clean: that is within what the Sales Manager can approve directly, with no need to wait for Legal. If those conditions aren't met, it can't go out first.

**"They say these are standard terms and can't be changed."** It still has to be submitted. What has to be decided is whether to accept them, and who absorbs the difference (mirror).

**"We only agreed on LINE. Nothing's signed yet, right?"** Under Taiwan law, a contract is formed when the parties' declarations of intent agree; no writing is needed (Civil Code §153). An "OK" on LINE may well be an acceptance.

**"It's an existing customer. Why screen again?"** The lists are updated, and a customer's shareholders, end users and transshipment points change too. See `screening-checklist.md`.

## 6. What the deadline register should record, at a minimum

| Field | Example |
|---|---|
| Contract or transaction | A customer's 2027 annual sales confirmation |
| Counterparty | [company name] |
| Where the approval record is | [link] |
| Where the final version is | [link] |
| Payment due date, letter of credit expiry date, latest shipment date | |
| Non-renewal notice deadline | **Expiry date minus notice period** |
| Review date for exclusivity or minimum purchase quantity | |
| Limitation period reminder (18 months after the receivable falls due) | |

The plugin itself doesn't run on a schedule, so put reminders somewhere you look at every day: [FILL: shared calendar or ERP].

---

*Drafted by AI. Not legal advice.*
