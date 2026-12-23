# Contributing

[繁體中文](CONTRIBUTING.zh-TW.md)

## A new skill or step earns its place

Every skill description is loaded into every conversation, and every step costs tokens on every run. A new skill needs, in the same pull request:

- a set of routing phrases in `evals/routing.jsonl` (English, Chinese and mixed), including phrases that must **not** trigger it;
- at least one eval case;
- a description under the budget in `scripts/budget.toml`.

Prefer a reference file or a step inside an existing skill.

## Code decides, prompts advise

Anything that must always come out the same way (the colour, who decides, dates, redline checks) belongs in a script with a test, not in SKILL.md prose. Scripts use the Python standard library only.

## Languages

- **Skill instructions** (`SKILL.md`, `references/`, `core/`) are written in English only. Descriptions carry Chinese trigger words.
- **Human-facing content** (room templates, packs, jurisdiction notes, README, LIMITS) lives in parallel `en/` and `zh-TW/` trees or `X.md` and `X.zh-TW.md` pairs.
- **The source of truth is the language of the governing law.** For Taiwan content, the zh-TW file is authoritative and the English file is a translation.
- `scripts/check_parity.py` checks heading counts, `{{fields}}`, TOML keys and CSV headers across each pair. A translation not yet done goes in `TRANSLATION_PENDING` with the date; the check skips it and lists it.

## Law

A jurisdiction note or pack position that states law needs the source (statute and article, or case number) and a `verified_date`.

## Before you open a pull request

Run the five checks in the README. Do not include real contracts, client names or personal data in examples or evals.
