Adapted from Anthropic legal/vendor-check, with parts of claude-for-legal commercial-legal/amendment-history (Apache-2.0). Changes: it answers from the room's own files and from documents the user hands over instead of searching connected systems, and it adds a which-text-controls check across amendments.

# Vendor check: "what do we have with X?"

Read when someone asks what we have signed with a vendor, customer or partner, before a renewal, or before starting new work with them. It works for any counterparty, not only vendors.

## 1. Identify the counterparty

- Look up `counterparties.csv`. Match the legal name, trade names, abbreviations and English or Chinese forms ("台灣微軟" and "Microsoft Taiwan Corporation").
- Groups: ask whether the user means one entity or the whole group. Contracts with a parent or a sister company do not automatically cover this one.
- If two rows could match, ask which. Do not merge them.

## 2. Look only where the room looks

Read, in this order:

1. `contracts/index.csv` for executed contracts, and the files they point to.
2. `obligations/register.csv` for open duties and dates.
3. `decisions/` for reviews, accepted risks, matters ready to sign, and anything still pending.
4. `requests/` for open matters involving them (a questionnaire, a dispute, a data request).
5. `playbook/` rows marked `observed` that cite their contracts.

Do not search mail, chat, calendars or a document store on your own. If the user wants those checked, ask them to hand over the files, or to run the search and paste the results. Say plainly which sources were read and which were not; a "nothing found" from the room alone is not "nothing exists".

## 3. What each agreement says

For each document found:

| Field | Content |
|---|---|
| Type | NDA, MSA, order form, SOW, DPA, SLA, licence, amendment |
| Status | in force, expired, ready to sign, in review, superseded |
| Dates | signed, start, end; auto-renewal and its notice period |
| Parent | which agreement it hangs under, if a child |
| Key terms | cap, governing law, termination rights, exclusivity, price changes |
| Where | file location and sha256 from the index |

## 4. Which text controls

When there are amendments, side letters or several order forms, the current position on a clause may not be in the base agreement.

- Order the documents by date and by the parent-child chain.
- For a clause the user asks about (price, cap, termination, data), trace it: the original wording, each change with its document and date, and the wording that controls today, quoted.
- Watch for: an amendment that replaces a whole section silently dropping an earlier change; an order form whose terms override the MSA ("in case of conflict, this order form prevails"); terms incorporated by a URL that may have changed since signing.
- If two documents conflict and neither says which prevails, say so. Do not choose.

## 5. Gaps

Compare what exists with what the relationship needs. The usual set:

| Needed when | Document |
|---|---|
| Any exchange of non-public information before a contract | NDA (or confidentiality in the main agreement) |
| An ongoing relationship | Main agreement (MSA or terms) |
| They process personal data for us, or we for them | Data processing terms |
| Specific work or deliveries | SOW or order form under the main agreement |
| We depend on their service being up | Service levels |
| The contract requires insurance | A current certificate on file |

Flag a gap only when the relationship calls for it, and say why: "They host our customer data, and there are no data processing terms on file."

## 6. Old agreements still biting

An expired or terminated agreement can still bind: confidentiality, data deletion or return, non-solicitation and exclusivity periods, indemnities, audit rights, and payment of amounts already due. List any that survive, with the clause and the date they end. Add any that has a date and no register row to `obligations/register.csv` after the person confirms the owner.

## 7. Output

1. One line first: what we have with them, and anything due within 90 days or overdue.
2. The agreements table.
3. Gaps, and surviving duties from old agreements.
4. Upcoming dates: notice deadlines first, using `renewal-dates.md`.
5. Sources read and not read.

End with `Colour:`, `Coverage:`, `Decided by:` only if the answer leads to a decision on one contract; then hand that contract to `triage`.
