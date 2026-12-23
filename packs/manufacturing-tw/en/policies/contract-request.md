---
translation_of: zh-TW
file: policies/contract-request
pack: manufacturing-tw@0.1.0
language: en
state: template
written_by: Claude (AI)
---

# Internal Contract Request and Review Process

In one sentence: **anything that puts the company under an obligation comes in through the same entry point, leaves the same kind of record, and gets sealed in the same place.**

In a factory, "the same entry point" matters more than how many steps the process has. Contracts aren't only in sales' inboxes; they are also in purchasing's ERP, in quality assurance's folders and in the plant manager's desk drawer. Without one entry point, nobody knows what the company has signed.

---

## Light process (< 20 documents needing review per month)

Everyday purchase orders and delivery notes don't count. Only these count: customer contracts or purchasing terms, framework agreements, quality agreements, contract manufacturing agreements, subcontract processing agreements, equipment contracts, confidentiality agreements, and purchase orders whose back-page terms have been changed.

```
① Requester fills in the request form ──▶ ② Legal Point Person checks three tables ──▶ ③ Approver decides ──▶ ④ Seal ──▶ ⑤ File + add to the key dates tracker
```

| Step | Who | What they do | Output |
|---|---|---|---|
| ① Request | Requester (sales, purchasing, production control, quality assurance, plant manager) | Fill in `policies/contract-request-form.md`, attaching an **editable file** and all of the other side's attachments and referenced documents (for example, a supplier manual) | Request form |
| ② Check | Legal Point Person | Three questions, in order: (a) Does it trigger `reserved.md`? (b) Which row and which amount band in `matrix.md`? (c) How does it differ from the playbook? | One paragraph: who the approver is, what the differences are, and whether any outside counsel condition E1–E9 is met |
| ③ Decide | The approver named in `matrix.md` | Decide each difference one by one; write each decision back into the playbook or an acceptance record | Approval record |
| ④ Seal | Custodian of the company seal and representative's seal / e-signature administrator | **No approval record, no seal** | Signed version |
| ⑤ File | Legal Point Person | Store the final signed version; enter delivery dates, warranty expiry, tooling return, the non-renewal notice deadline and payment dates in the key dates tracker | Contract index + key dates tracker |

**Step ④ is the only enforcement point in the whole process.** Any earlier step can be skipped, but "no approval record, no company seals" is a rule you can actually enforce.

**A department seal is a seal too.** In many factories, purchase orders are stamped with a "Purchasing Department" seal or a manager's personal seal. Decide which seals may be used externally and which documents each may be used on, and write it into `bu/all.md`.

## Delivery date confirmation: no legal review, but it can't be skipped

Before sales replies to a customer with a delivery date, production control must confirm the three numbers in `delay-cascade.md` (upstream confirmed lead time + production time + buffer). This step needs no request form, but it must leave a record: attach the upstream confirmation to the order acknowledgement file. Anything shorter than those three numbers added together triggers S1 and goes through the reserved matters route.

## Full process (20–100 per month)

The same five steps, except that in step ② `triage` calculates the colour, and step ③ follows the G1–G6 gates of `review`:

| Colour | Meaning | Who handles it | Suggested turnaround |
|---|---|---|---|
| GREEN | Within authority, on our terms, every important dimension has an `approved` position | The approver decides directly | [FILL: 1 business day] |
| YELLOW | There are deviations, but no reserved matter is triggered | Legal Point Person + approver | [FILL: 3 business days] |
| RED (not configured) | The room is missing a setting, so the system can't judge | Legal Point Person fills in the setting first | n/a |
| RED (substantive) | Triggers a reserved matter or exceeds authority | General Manager; bring in outside counsel when E1–E9 is met | [FILL: 5 business days or more] |

**The reality of a cold start:** in the early days, because almost all of the playbook is still `template`, most contracts will come out RED (R6). That is normal. Every decision written back means one less RED on the next contract of the same kind. If the share of REDs hasn't fallen after three months, the problem is usually that **decisions aren't being written back**, not that the process is too strict.

## How turnaround time is counted

The clock starts when the **request form is complete**. If information is missing, the Legal Point Person lists everything that is missing **once**, rather than asking for one item at a time.

## The four questions requesters ask most

**"The customer needs it signed back tomorrow. Can we sign now and sort it out later?"** No. What you can do is check whether there are only one or two differences and ask the approver to decide the same day. The real fix is **sending it for review early**: a large customer's general purchasing terms and quality agreement should be reviewed before your first quotation, so that later purchase orders only need a check on amount and delivery date.

**"The other side says these are group standard terms and can't be changed."** If they can't be changed, they still go for review, because the decision is "do we accept them", not "do we change them". If you accept, keep an acceptance record.

**"It's only a purchase order; surely it doesn't need review?"** It depends on the back-page terms. Under Civil Code §160 II, the moment you ship, you may have accepted every term on the back of the purchase order (TW-302, TW-303). Once a large customer's back-page terms have been reviewed and approved, later purchase orders on the same version don't need to be sent again.

**"Quality assurance says the quality agreement is QA's business."** The batch defect and recall clauses in a quality agreement are often worth more than a whole year of orders. That's why it is `sell.quality_agreement` and must be decided under the authority matrix.

## After signing

Signing is the beginning. The key dates tracker should record at least:

| Field | Example |
|---|---|
| Contract | A customer's 2027 supply agreement |
| Other party | [Company name] |
| Location of approval record | [Link] |
| Location of final signed version | [Link] |
| Non-renewal notice deadline | **Expiry date minus notice period**, not the expiry date |
| Next date a price adjustment can be notified | The review date of the raw material index |
| Warranty expiry date | Counted per batch; record the last batch |
| Molds and fixtures | Where they are, who owns them, when they are returned |
| Other obligations and owner | e.g. a compliance declaration every year, owned by the QA manager |

The plugin doesn't run on a schedule by itself, so reminders need to live **somewhere you look at every day**: a shared calendar, ERP reminders, or a project management tool. [FILL: where reminders live]

---

*Drafted by AI. Not legal advice.*
