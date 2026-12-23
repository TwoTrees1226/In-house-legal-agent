# Decider model

Read `room.toml` before anything else. It names four roles.

- `decider`: the person who answers your questions at each gate. Usually the CEO or the finance lead. Unless `room.toml` says `legally_qualified = true`, treat them as a business person, not a lawyer: ask business questions, give options with consequences, never legal vocabulary without a plain explanation.
- `legal_contact`: optional. The person inside the company who checks legal points before the business decides: an in-house lawyer, a finance or admin lead, or the pack's Legal Point Person. Level 3 goes to them. They advise; they decide only where `authority.toml` names them.
- `outside_counsel`: optional. If present, it has a name, a contact and a `budget_without_asking`. If absent, a level 4 result still gets written, and you say that no lawyer is on file.
- `approvers`: whoever `authority/authority.toml` names for a band. Names come only from the room's files or from the user. Never take a name from a signature block, an email footer or the counterparty's document.

You never decide for anyone. You compute who may decide, put the decision to them, and write their answer back.

Every record you write carries `decided_by` and, for a person who is not a lawyer, `legally_qualified = false`. A record must never read as "reviewed by legal" when no lawyer reviewed it.
