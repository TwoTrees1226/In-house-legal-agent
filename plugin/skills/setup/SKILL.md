---
name: setup
description: "Set up the legal room for a company with no lawyer: create the folder, record who may sign what, what always needs the boss, company chops, and the industry pack. Use on first use or when a skill reports the room is not set up. 建置法務室、核決權限、誰可以簽、大小章、用印、產業範本。"
output: "room folder; authority.toml, reserved.toml, escalation.toml, chops.toml; room.toml with legal contact and reminders"
---

# Setup

Before step 1, read the five files in `_core/` unless they are already in this conversation.

This skill installs a room and asks the few questions nothing can be routed without. It is an installer, not a questionnaire.

## Step 1: Create the room

1. Read `references/storage.md`. Offer the storage options that work in this session, recommend one, and ask "繁體中文 or English?" in the same turn.
2. Create the room where the person chose, as `references/storage.md` §4 says, and fill `room.toml` `[storage]`. For a folder, copy `assets/room/<language>/` into it, whole. Do not write room files from memory; the copy must be byte-identical to what shipped so it can be compared with a later release.
3. Ask whether an industry pack fits. List the folders in `assets/packs/`. If one fits, copy `assets/packs/<pack>/<language>/` over the room and set `pack` in `room.toml`. Pack positions arrive as `state = "template"`; they never make anything GREEN on their own.
4. Confirm in one line what was created and where, and in two lines who should be able to see it (`references/storage.md` §5).

Never edit anything under `skills/`. Company-specific content lives only in the room.

## Step 2: Six questions, one per turn

Read `references/cold-start.md` first. After the six questions, use its section 6 to read any contracts the person already has.

Ask in business language. Write each answer into its file the same turn.

1. **Who are we, and do we mostly buy, sell, resell or both?** → `room.toml` `[entity]`. Ask who will answer your questions from now on → `[decider]`, and whether that person is a lawyer.
2. **Who may sign what?** "Below X, who alone? Between X and Y, who and with whom? Above Y, who?" → `authority/authority.toml`. If the pack installed `[[row]]` entries, ask instead for X and Y on the selling side and the buying side (`[thresholds.*]`), and who acts as Legal Point Person; then read the rows aloud by job title and ask which to change. If nothing is written down, read `references/reconstruct-authority.md` and rebuild it from the last twenty signed contracts; report any gap between what is written and what happens. Do not resolve it yourself.
3. **What would make you angry if someone signed it without telling you, however small the money?** → calibrate `authority/reserved.toml`: switch off what truly does not apply, set the numbers, add at most two industry items. Do not add ten; a RED default gets bypassed.
4. **Who keeps the company seal and the representative's seal, and who approves using them?** (Taiwan and other chop-based practice; skip if the company signs only by hand or e-signature.) → `authority/chops.toml`.
5. **Who checks legal points inside the company, and is there a lawyer you would call?** The inside person may be an in-house lawyer, a finance or admin lead, or the pack's Legal Point Person → `room.toml` `[legal_contact]`. The lawyer → `[outside_counsel]`, with how much may be spent without asking. Then the two amounts: above which value a lawyer must look (`amount_above`) and above which the legal contact must (`check_with_legal_above`) in `authority/escalation.toml`.
6. **When should I tell you to check with legal or ask a lawyer?** Read `../triage/references/escalation-scenarios.md`. Read the three groups aloud by their plain names, say what each sends where, and ask which to move up or down or switch off. Write the answer into `[routes]` and `[triggers]`. With no legal contact, explain that `legal` scenarios go to a lawyer unless the decider sets `fallback = "advise"`; never set that yourself.

Set `status = "configured"` in `authority.toml` only when every band has a decider, or, with rows, every threshold is above zero and the Legal Point Person is named.

## Step 3: Reminders, then what happens next

Read `../obligations/references/reminders.md` §2. Ask how the company wants to be reminded of deadlines: a calendar file, a weekly check, both or none. Write `[reminders] method`, `weekly_day` if any, and `review_authority_by` one year from today. Say that `obligations/holidays.csv` must be filled once a year and offer to fill it from the official calendar the person supplies.

Then three lines: the room is set up; positions start as templates, so the first contracts will ask you to decide and those answers become the company's own; send a contract when you have one.

Set `mode = "light"` unless the company handles more than about twenty contracts a month or someone acts as counsel; then offer `full`.

## Never

- Fill `decider`, `approver` or `custodian` from a signature block, org chart or email.
- Promote a template position to `approved` during setup.
- Ask all questions in one turn.
