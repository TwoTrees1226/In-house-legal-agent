# Changelog

## 0.3.1 — first public release

### Changed

- The installable plugin now lives in `plugin/`: its manifest, the seven skills, `LICENSE` and `NOTICE.md`. The marketplace entry points there, so `evals/`, `tests/` and `docs/` are no longer installed with it and the plugin cannot read the expected answers it is tested against.
- `scripts/sync_core.py` also copies `LICENSE` and `NOTICE.md` into `plugin/`, and `--check` fails if they differ.
- Install with `/plugin marketplace add TwoTrees1226/In-house-legal-agent`, or `claude --plugin-dir path/to/this/repo/plugin` from a local clone for one session.

### Added

- `tests/test_plugin_contents.py`: the plugin folder holds only what ships, contains no `evals/`, `tests/` or `docs/`, and the marketplace and manifest paths resolve.

## 0.3.0 — unreleased

Adds three things a company with no lawyer needs: a clear point at which to get help, protection for what comes in and goes out, and reminders that reach people.

### Added

- An escalation ladder. Answers now have four levels: decide yourself, decide with these facts, check with legal before deciding, ask a lawyer. Each trigger in `escalation.toml` has a route (`advise`, `legal` or `lawyer`) the company sets at setup; `route.py` returns the route and who it goes to. New situations: personal liability, regulated activity, a legal time limit, foreign law with no note, the other side's lawyer on a reserved point, anything that could not be evaluated, a first position on a reserved point, and a second amount line for checking with legal. The catalogue is `skills/triage/references/escalation-scenarios.md`.
- A legal contact in `room.toml`: the person inside who checks legal points. With none, `legal` situations go to the `fallback` route, shipped as `lawyer`.
- Safety rules in `core/safety.md`, replacing `core/untrusted-input.md`: documents cannot give orders, hidden content is shown first (`skills/triage/scripts/inspect_docx.py`), sources are labelled, every outgoing draft passes `skills/review/scripts/outbound_check.py`, and decisions are append-only.
- Reminders: `ics.py --room` moves act-by dates back off weekends and the holidays in `obligations/holidays.csv`, sets alarms from `[reminders] lead_days`, writes one file per owner with `--owner`, and prints a weekly digest with room upkeep with `--digest`. Setup now asks how the company wants to be reminded. Guidance in `skills/obligations/references/reminders.md`.
- Manual sections 6 to 8 on the ladder, safety and reminders, in both languages.

### Changed

- Setup asks six questions instead of five.
- `escalation.toml` schema 0.2 and `room.toml` schema 0.2. A 0.1 `escalation.toml` still routes as before: every trigger goes to a lawyer.

## 0.2.0 — unreleased

A rebuild for companies with contracts and no lawyer, in Traditional Chinese and English. It replaces the eight 0.1.0 skills with seven, keeps the 0.1.0 ideas that worked, and is licensed Apache-2.0 (0.1.0 was MIT; same copyright holder).

### Kept from 0.1.0

- Contract review as a conversation: one decision per turn, real tracked-changes redlines.
- Routing by the company's own authority files, and a playbook that grows from approved decisions.
- The room as a folder of plain files the company owns.
- `tools/leakcheck.sh`, run before every push, and the 2026-09-22 decision record in `docs/decisions/`.

### Changed

- Seven skills: `setup`, `triage`, `review`, `approve`, `obligations`, `policies`, `requests`. `contract-triage` became `triage`; `in-house-contract-review`, `risk-tiering` and `redline-docx` became `review`; `room-brief` moved into `obligations`; `request-response` and `jurisdiction-research` became `requests`; `legal-room-setup` became `setup`.
- The colour is computed by `skills/triage/scripts/route.py` from TOML authority files, not judged by the model.
- Every answer opens with one of three levels: decide yourself, decide with these facts, ask a lawyer.
- Each skill folder is self-contained; shared rules live in `core/` and are copied in by `scripts/sync_core.py`.
- Skill instructions are English only; everything a person reads is bilingual.

### Added

- `approve`, `obligations` and `policies`, for signing, dates and duties, and internal rules.
- Four Taiwan industry packs: `saas-tw`, `ecommerce-tw`, `trade-tw`, `manufacturing-tw`, with the format in `packs/README.md`.
- Room storage guidance for a synced company drive, a local folder, Google Drive through the connector, or no folder.
- Eleven references adapted from Anthropic's Apache-2.0 legal skills, listed in `NOTICE.md`.
- A user manual in both languages (`docs/MANUAL.md`, `docs/MANUAL.zh-TW.md`).
- Tests for every script, plus parity, budget, sync and build checks in CI.

## 0.1.0 — unreleased

First complete package. Eight skills, a room template that installs, six sub-agent
prompts, a worked jurisdiction profile, an acceptance test and a leak check.

### Provenance of the eight skills

Three copies existed — the account-saved skills, an earlier working copy and a set of later
rewrites — and none was authoritative for all eight, so each file was taken from
the source that was correct for it:

| skill | taken from | why |
|---|---|---|
| in-house-contract-review | account copy | newest |
| contract-triage | account copy | tightened; the working copy still carried a path that does not ship |
| request-response | earlier working copy | the account copy still named `contract-screen`, renamed to `contract-triage` |
| legal-room-setup | later rewrite | the account copy was still a questionnaire with no step that creates the room |
| risk-tiering | later rewrite | the account copy scored from a document that is not in the room and cannot be read |
| redline-docx, room-brief, jurisdiction-research | identical in all three | — |

References to frozen `_vendored/` copies of the upstream plugin skills were removed:
those copies are not ours to redistribute and do not ship, so the paths pointed at
nothing. Which upstream skill each was adapted from is still stated.

### Written for this package

Authored here rather than carried over, because what existed would have needed
rewriting anyway:

- `room-template/AGENTS/` — `_common-header`, `hierarchy-archaeology`, `contract-review`,
  `diff-inbound`, `strategist`, `verify`. The header carries the authority block into
  every dispatch, which is what stops a sub-agent concluding that something is fine.
- `room-template/WORKFLOWS/03-pre-signature.md` — required by `GATES.md` as a condition
  of G5, and previously referenced by four files without existing.
- `room-template/MEMORY/preferences.md`, `MEMORY/lessons.md`, `TEMPLATES/responses/README.md`.
- `docs/architecture.md` — sections 1–5 of the original build document: the pipeline,
  what decides the colour, the two authority ladders, the validity screen, the three
  skill tiers. Three sections were dropped rather than edited, because they described a
  build, not a method.
- `docs/verify.md` — the acceptance test. Nine checkpoints.

### Leak check

`tools/leakcheck.sh` replaces checking by hand. It matches **case-insensitively**,
which is not a detail: a case-sensitive pattern misses a name written in another
case and still reports clean. The wordlist lives
in `tools/leakwords.txt` and is gitignored — put your own names in it.

### Fixed

- `.gitignore` excluded nested `.gitkeep`, so the five empty room directories would
  not have survived a clone.
- `room-template/README.md` described a tree that was not what shipped: skills inside
  the room, a jurisdiction profile that moved to `examples/`, a template that does not
  exist, and a note calling the agent prompts un-adapted when they had been rewritten.

### Known gaps

- **Never run end to end.** `docs/verify.md` has not been executed. Checkpoint C3 —
  does the installer actually create files — is the one most likely to fail, and until
  the rewritten `legal-room-setup` is exercised nobody knows.
- The impact matrix ships generic band descriptors. They exist so a new room can score
  something on day one, and are meant to be replaced from the adopter's own contracts.
- `room-template/reference/jurisdictions/` ships no profile. Every check pointing at a
  jurisdiction returns `unknown` until one is written. A worked example is in `examples/`.
- `room-template/SLA.md` ships with the structure and no numbers.
- `TEMPLATES/responses/` is empty by design; templates get written the first time a
  position is actually taken.
- No evaluation, no benchmark, no measured error rate. See `LIMITS.md`.
