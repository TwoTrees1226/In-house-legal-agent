# Escalation scenarios: when to check with legal or ask a lawyer

Read at triage step 4, at review when a new point opens, in `requests` at step 3, and at setup question 6. Each scenario is a trigger name in `authority/escalation.toml`. Add a trigger name to `escalation_triggers` in the findings only when the facts fit; `route.py` decides the level from the room's `[routes]`.

## The ladder

| Route | Level | What happens |
|---|---|---|
| `advise` | unchanged | The business decides; one line suggests a quick check. |
| `legal` | 3, check with legal | The room's legal contact looks before the business decides. |
| `lawyer` | 4, ask a lawyer | Work on the point stops; a lawyer brief is written. |

With no legal contact on file, `legal` scenarios go to the `fallback` route (shipped as `lawyer`). A company may set `fallback = "advise"` in setup if it accepts that risk; the decider must say so.

## Stop and ask a lawyer (shipped as `lawyer`)

| Trigger | Fits when | Bring to the lawyer |
|---|---|---|
| `litigation_or_threat` | a lawyer's letter, 存證信函, a claim, a court paper, "we will sue", a settlement | the letter, the contract, a timeline, the deadline |
| `regulator_or_authority_contact` | an inspection, an inquiry, a fine notice or a licence question from a public body | the notice, who received it, the deadline |
| `employment_termination_or_dispute` | ending someone's employment, a complaint, a labour dispute | the contract, the reason, the record so far |
| `criminal_exposure` | fraud, bribery, data theft, anything that could be a crime by or against the company | facts only; collect nothing new without the lawyer |
| `ip_assignment_out` | the company gives away ownership of its IP or code | the clause, what the IP is worth to the company |
| `personal_data_breach` | personal data was lost, leaked or reached the wrong person | what, how many people, when it was found |
| `personal_liability` | a person, not the company, would be bound: a personal guarantee, the representative's personal seal as guarantor | the clause, whose name |
| `amount_above` | value is above `amount_above` | the deal summary |

## Check with legal first (shipped as `legal`)

| Trigger | Fits when |
|---|---|
| `regulated_activity` | the matter touches a regulated area: personal data use beyond the contract, advertising or health claims, financial services, consumer standard terms, licensed activity |
| `statutory_deadline` | a time limit set by law runs (a response period, a data subject request, an objection period) |
| `foreign_law_without_note` | the governing law is not home and `jurisdictions/` has no note for it |
| `counterparty_lawyer_on_reserved_point` | the other side's lawyer is negotiating an R1 to R5 point |
| `could_not_evaluate` | added by `route.py` when any test is listed in `unevaluated` |
| `check_with_legal_above` | value is above `check_with_legal_above` |

## Worth a quick check (shipped as `advise`)

| Trigger | Fits when |
|---|---|
| `first_position_on_reserved_point` | the decider is about to set the company's first `approved` position on an R1 to R5 point. Once set, it applies to every later contract, so a one-time check is cheap |

## Pack scenarios

Industry packs add some of these. Routes ship in the pack's `escalation.toml`.

| Trigger | Route | Fits when |
|---|---|---|
| `shareholder_or_board_resolution` | `lawyer` | the document needs or is a shareholders' or board resolution |
| `financing_or_ma_document` | `lawyer` | investment, loan, share transfer, merger or sale of the business |
| `sanctions_or_export_control_hit`, `export_control_hit` | `lawyer` | a party, destination or item matches a sanctions or export-control list |
| `product_safety_incident_or_recall`, `product_safety_or_recall`, `product_injury_or_recall` | `lawyer` | a product hurt someone, may be unsafe, or may be recalled |
| `consumer_group_action` | `lawyer` | many consumers complain together, or a consumer body acts |
| `workplace_or_environmental_incident` | `lawyer` | an injury at work, a pollution event or an inspection about either |
| `reserved_fallback_rejected` | `legal` | the other side rejected our last fallback on an R1 to R5 point |
| `exposure_unbounded` | `legal` | our liability or indemnity has no cap |
| `foreign_governing_law` | `legal` | the governing law is not home (the trade pack ships this off, because foreign law is routine there) |
| `foreign_court_exclusive` | `legal` | only a foreign court may hear disputes |

## Do not escalate

- A clause that only looks harsh. Harshness is a negotiation point for `review`.
- A point an `approved` position already covers, unless a trigger above also fits.
- Because you are unsure of the law and the matter is small: label the statement `[general knowledge, verify]` and use `advise`, not `lawyer`.
