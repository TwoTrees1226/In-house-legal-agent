---
translation_of: zh-TW
file: policies/contract-request
language: en
pack: saas-tw@0.1.0
---

# Internal Contract Request and Review Process

In one sentence: **anything that puts the company under an obligation comes in through the same entry point, leaves the same kind of record, and gets sealed or e-signed in the same place.**

"The same entry point" matters more than how many steps the process has. Without one entry point, contracts are scattered across everyone's inboxes and LINE chats, and nobody knows what the company has signed.

---

## Light process (< 20 per month)

```
① Requester fills in the request form ──▶ ② Legal Point Person checks three tables ──▶ ③ Approver decides ──▶ ④ Seal / e-sign ──▶ ⑤ File + add to the key dates tracker
```

| Step | Who | What they do | Output |
|---|---|---|---|
| ① Request | Requester (sales, purchasing, department head) | Fill in `policies/contract-request-form.md`, attaching an **editable file** (Word) and all of the other side's attachments | Request form |
| ② Check | Legal Point Person | Three questions, in order: (a) Does it trigger `reserved.md`? (b) Which row and which amount band in `matrix.md`? (c) How does it differ from the playbook? | One paragraph: who the approver is, what the differences are, and whether any outside counsel condition E1–E6 is met |
| ③ Decide | The approver named in `matrix.md` | Decide each difference one by one; write each decision back into the playbook or an acceptance record | Approval record |
| ④ Sign | Seal custodian / e-signature administrator | **No approval record, no seal and no e-signature request** | Signed version |
| ⑤ File | Legal Point Person | Store the final signed version; enter the non-renewal notice deadline, payment dates, delivery dates and confidentiality expiry date in the key dates tracker and the calendar | Contract index + key dates tracker |

**Step ④ is the only enforcement point in the whole process.** Any earlier step can be skipped, but "no approval record, no company seal or e-signature" is a rule you can actually enforce.

> **Jurisdiction swap:** Company seals are a Taiwan / East Asia practice; elsewhere the control point is signatory authority (board resolution, signing policy) and the e-signature platform admin. For the validity of electronic signatures, look up your local law (e.g., US ESIGN/UETA, EU eIDAS, UK Electronic Communications Act 2000).

## Full process (20–100 per month)

The same five steps, except that in step ② `triage` calculates the colour, and step ③ follows the G1–G6 gates of `review`:

| Colour | Meaning | Who handles it | Suggested turnaround |
|---|---|---|---|
| GREEN | Within authority, on our template, every important dimension has an `approved` position | The approver decides directly | [FILL: 1 business day] |
| YELLOW | Has deviations, but no reserved matter is triggered | Legal Point Person + approver | [FILL: 3 business days] |
| RED (unconfigured) | The room is missing setup, so the system can't judge | Legal Point Person fills in the setup first | — |
| RED (substantive) | Triggers a reserved matter or exceeds authority | CEO; bring in outside counsel when E1–E6 is met | [FILL: from 5 business days] |

**The reality of a cold start:** early in adoption, because almost every playbook row is `template`, most contracts will be RED (R6). That is normal. Every decision written back means one fewer RED for the next contract of the same type. If the share of REDs has not dropped after three months, the problem is that **decisions are not being written back**, not that the process is too strict.

## How turnaround time is counted

It starts **when the request form is complete**, not when the requester first mentions it on Slack. If information is missing, the Legal Point Person lists everything that's missing **once**, rather than asking for one item at a time.

## The three questions requesters ask most

**"The customer wants to sign tomorrow. Can we sign first and review later?"** No. What you can do: confirm whether there are only one or two differences, and ask the approver to decide that same day. The real fix for urgent deals is **sending for review earlier** — sales should send the customer's contract version at the quoting stage.

**"The other side says this is a standard contract and can't be changed."** A contract that can't be changed still has to be reviewed, because what you're deciding is "do we accept it", not "do we change it".

**"It's just a quote / purchase order, surely it doesn't need review?"** Check the terms on the back or behind the link. A quote the other side signs and returns, clicking "I agree", even "OK, let's do it" in LINE, may all form a contract (TW-23).

> **Jurisdiction swap:** TW-23 rests on Civil Code (民法) art. 153 (a contract is formed by agreement, without any required form); common law is broadly similar (offer, acceptance, consideration), but some contracts must be in writing (e.g., under the statute of frauds).

## After signing

Signing is the beginning, not the end. The key dates tracker should record at least:

| Field | Example |
|---|---|
| Contract | A customer's subscription contract 2027 |
| Other party | [company name] |
| Location of approval record | [link] |
| Location of final signed version | [link] |
| Non-renewal notice deadline | **Expiry date minus the notice period**, not the expiry date |
| Next date a price change can be notified | |
| Other obligations and owners | e.g., deliver a quarterly SLA report, Head of Engineering |

The plugin itself does not run on a schedule, so put reminders **somewhere you look every day**: a shared company calendar, or due-date reminders in your project management tool. [FILL: where reminders live]
