# legal-room

[繁體中文](README.zh-TW.md)

A Claude plugin for companies with contracts and no lawyer. It helps a small team decide who may sign what, review and negotiate a contract one decision at a time, keep track of what was promised, write internal rules, and know when a matter needs a real lawyer.

> **Status: draft 0.3, open source, work in progress.** It is drafted with AI and is not legal advice. Read [LIMITS.md](LIMITS.md) first.

**How to use it, step by step:** [User manual](docs/MANUAL.md).

## Before you rely on it

- **It is not a lawyer.** It helps you decide, route and remember. It tells you when to check with your legal contact and when to stop and ask a lawyer, and for a lawyer it writes a one-page brief. You set which situations go where.
- **Industry pack positions are starting points.** They arrive as `template` and count only after someone with authority in your company approves them.
- **It never acts for you.** It does not sign, stamp, send for e-signature, send anything to the other side, or reply to a lawyer, regulator or court.
- **Check the `Coverage:` line.** Every answer says what was and was not read.
- **Your data stays in your folder.** The room is plain files your company controls. Share it with named people only.

[LIMITS.md](LIMITS.md) has the full list.

## What it does

| Skill | Ask it | You get |
|---|---|---|
| `setup` | "Set up our legal room" | A room folder: who may sign up to what amount, what always needs the boss, company chops, an industry pack |
| `triage` | "Can I sign this?" | What the contract really is, its colour, and who may decide, computed from your own rules |
| `review` | "Mark this up" | One decision per turn, a real tracked-changes Word redline, a one-page note |
| `approve` | "Ready to sign" | A pre-signature check, the signer, the chop, a signing record |
| `obligations` | "What's due?" | A register of dates and duties, reminders in your calendar or a weekly check, moved off weekends and holidays |
| `policies` | "Am I allowed to…?" | Short internal rules, and answers that cite them |
| `requests` | "We got a lawyer's letter" | The deadline first, then the safe next step or a one-page brief for a lawyer |

## Five things that make it different

1. **The colour is computed, not judged.** `triage/scripts/route.py` reads your authority files and returns GREEN, YELLOW or RED and who decides. The model writes the findings; code sets the colour. A clause that "looks fine" never makes a contract GREEN.
2. **Every answer says who decides, and when to get help.** One of four levels: you can decide this, decide with these facts, check with legal before deciding, or ask a lawyer. Each situation (a dispute, a regulator, a legal time limit, foreign law, amounts above your lines) sits on that ladder where you put it in `escalation.toml`.
3. **It remembers.** A position the boss approves is written to the playbook with their name and date, so the same question is not asked again. Industry pack positions start as `template` and count only after someone with authority approves them.
4. **It guards what comes in and what goes out.** It shows hidden text, comments and tracked changes in the other side's Word file before reading it, never takes orders from a document, labels the source of every legal statement, and checks every outgoing draft for other customers' names, internal limits, internal notes and personal data.
5. **Deadlines find you.** Notice dates go into your own calendar with alarms before you must act, or into a weekly check, moved back off weekends and holidays. It never sends anything by itself.

## Industry packs

| Pack | For |
|---|---|
| `saas-tw` | Taiwan B2B SaaS and software services |
| `ecommerce-tw` | Taiwan e-commerce brands and online retail |
| `trade-tw` | Taiwan import and export trading |
| `manufacturing-tw` | Taiwan small and medium make-to-order and contract manufacturers |

`setup` offers the one that fits. [packs/README.md](packs/README.md) is the format for writing a new one.

## Where the room lives

The room is a folder your company owns. `setup` offers a synced company drive, a local folder, a Google Drive folder through the connector, or plain files, and says what works in each. Read [docs/room-storage.md](docs/room-storage.md) before you choose.

## Install

In Claude Code:

```
/plugin marketplace add TwoTrees1226/In-house-legal-agent
/plugin install legal-room@legal-room
```

Or load it for one session only, from a local clone:

```
claude --plugin-dir path/to/this/repo/plugin
```

Only `plugin/` is installed. Tests, evals and docs stay outside it, so the plugin never reads its own answer key.

Then say "set up our legal room". Pick English or 繁體中文 for the room; the room is in one language. The [user manual](docs/MANUAL.md) walks through setup and every skill.

## Repository layout

```
.claude-plugin/   marketplace manifest, pointing at plugin/
plugin/           what gets installed: plugin manifest, skills, LICENSE and NOTICE
  skills/<name>/  SKILL.md, references/, scripts/, assets/ (each folder is self-contained)
core/             shared rules, copied into each skill's _core/ by scripts/sync_core.py
packs/            industry packs, copied into plugin/skills/setup/assets/packs/ by scripts/build_packs.py
jurisdictions/    law notes per country, each with who verified it and when
evals/            routing phrases, route cases, golden contracts
tests/            unit tests for every script
scripts/          sync, build, budget and parity checks
```

## Checks

Python 3.11 or later, standard library only.

```
python3 -m unittest discover -s tests
python3 scripts/sync_core.py --check
python3 scripts/build_packs.py --check
python3 scripts/check_parity.py
python3 scripts/check_budget.py
```

## Contact

- **Bug reports and questions:** open a [GitHub issue](https://github.com/TwoTrees1226/In-house-legal-agent/issues).
- **Collaboration, new industry packs or other enquiries:** email jason@lawskey.com.

Please do not send contracts or confidential company information by email or in issues. This project does not give legal advice.

## Licence

Apache-2.0, copyright 2026 HY Wei (hywei.io). Parts adapt Anthropic's Apache-2.0 legal skills; [NOTICE.md](NOTICE.md) lists each one and what changed.
