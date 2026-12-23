# Limits

[繁體中文](LIMITS.zh-TW.md)

Read this before relying on anything the plugin says.

## It is not a lawyer

It helps a company decide, route and remember. It does not give legal advice, and nobody at the company should describe its output as a lawyer's opinion. On a dispute, a regulator, a dismissal, criminal exposure or anything your `escalation.toml` sends to a lawyer, its job is a one-page brief for a lawyer, and it says so. A situation you place lower on the ladder gets less help; that is your company's choice, recorded in the room.

## Nothing here is verified yet

| Item | Status |
|---|---|
| Industry pack positions | `template`: a starting point with sources, not approved for your company |
| Jurisdiction notes | Leads, not legal advice; every row has a `verified_date` and must be checked against the official text before use |
| Clause patterns and checklists | written by an AI from public sources; not reviewed |

A position counts only after someone with authority in your company approves it in the room.

## What it can get wrong

- **Reading.** It can miss a clause, misread a defined term, or not see a document that is only referred to. Every answer ends with a `Coverage:` line saying what was and was not read. Check it.
- **Law.** Laws change and differ by place. A note's `verified_date` says when it was last checked.
- **Facts.** It knows only what is in the room and the conversation.
- **Authority.** The colour is only as good as `authority.toml`. An unconfigured room makes everything RED on purpose.
- **Safety checks.** The hidden-content check covers Word files only, not PDFs or scans. The outbound check matches names, numbers and words; it does not understand meaning, so it can flag harmless text and miss a sensitive sentence written in other words. Read every draft before it goes.
- **Reminders.** Dates move back off weekends and the holidays you list, nothing more. Postal delivery time is not added, and a holiday list you did not fill in is not known.

## What it never does

Sign, stamp, send for e-signature, send anything to a counterparty, reply to a lawyer, regulator or court, send a reminder or a notice, or tick a box that declares something for a person. A person does each of those.

## Your data

The room is a folder of plain files you control. The plugin sends nothing anywhere by itself. Contracts you share in a conversation are handled under the terms of the Claude product you use.
