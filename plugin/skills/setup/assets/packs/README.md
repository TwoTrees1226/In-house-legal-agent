# Industry packs

An industry pack is seed data for a company's legal room: who may decide by contract type, what always needs the boss, starting positions for the contracts that industry signs, internal guidance, and the law those rest on. `setup` copies one pack's language tree over a new room. This file is the format every pack follows. `tests/test_packs.py` and `scripts/check_parity.py` enforce the parts code can check.

Edit packs here, never in `plugin/skills/setup/assets/packs/`; `scripts/build_packs.py` makes that copy.

## Naming

- Pack id: `<industry>-<jurisdiction code>`, lower case, e.g. `saas-tw`, `trade-tw`, `ecommerce-tw`, `manufacturing-tw`.
- Version in `PACK.md` front matter, starting at `0.1.0`.

## Layout

Both `zh-TW/` and `en/` hold the same files at the same paths. The tree mirrors the room, so a copy lands each file where the skills look for it.

```
packs/<pack>/<language>/
├── PACK.md                    what the pack is for, who it fits, adoption steps, what to fill in, limits
├── authority/
│   ├── authority.toml         who decides, by decision_type and amount (code reads this)
│   ├── reserved.toml          R1 to R6 calibrated, plus at most two industry items S1, S2 (code reads this)
│   ├── escalation.toml        when to ask a lawyer (code reads this)
│   ├── matrix.md              explains authority.toml: how to read it, how to count the amount
│   └── reserved.md            explains reserved.toml: each item with reasons and examples
├── bu/all.md                  company posture: sell, buy or both, and which playbooks apply
├── playbook/
│   ├── README.md              row format, the four states, dimension index, list of this pack's playbooks
│   └── <contract-type>.md     one file per contract type the industry signs often
├── policies/
│   ├── contract-request.md    internal request and review process (draft)
│   ├── contract-request-form.md
│   └── non-lawyer-guide.md    one page for staff: what you may do alone, what you must send, what never to sign
└── jurisdictions/<CODE>.md    the law the pack relies on, one row per point
```

Optional, only when the industry needs it: more `policies/*.md` (for example an export-control or product-recall procedure), and `templates/*.md` for forms or model clauses the company sends out. Do not add other top-level folders; skills do not look in them.

Copy the structure of `packs/saas-tw/` and change the content. Do not ship room files that `setup` already creates (`room.toml`, `authority/chops.toml`, the CSV registers).

## Front matter

Every `.md` file starts with YAML front matter. Required keys:

| Key | Value |
|---|---|
| `file` | path without extension, e.g. `playbook/distribution-sell` |
| `pack` | `<pack>@<version>` |
| `translation_of` | `zh-TW`, in every file of the `en/` tree of a Taiwan pack; absent in the source language |

`PACK.md` also carries `industry`, `language`, `jurisdiction`, `version`, `status: draft`, `verified_date`, `review_date` (six months later). `jurisdictions/<CODE>.md` carries `verified_date` and `review_date`.

Do not add reviewer or sign-off fields (no `qualified_here`, no `reviewed_by_*`). Limits are stated once, generically, in the last section of `PACK.md`.

## The TOML files

Keys are identical in both languages; only `label`, `deciders` and `who` are translated. TOML files carry no comments: every explanation (suggested values, why a trigger exists, which condition maps to which key) goes in `matrix.md` or `reserved.md`. Copy `packs/saas-tw/<language>/authority/*.toml` and change values.

**authority.toml**

```toml
schema = "legal-room/authority@0.1"
status = "unconfigured"
currency = "TWD"
source = "<pack>@<version>"
state = "template"

[legal_point_person]
role = ""
legally_qualified = false

[thresholds.sell]
bands = [0, 0]

[[row]]
decision_type = "sell.distribution"
label = "..."
side = "sell"
deciders = ["Head of Sales", "Head of Sales + Finance", "CEO"]
legal_role = "review"
```

- Always ship `status = "unconfigured"` and thresholds as zeros; put suggested starting values in `matrix.md`, next to the thresholds they belong to. `setup` asks for the real numbers.
- `decision_type` is `<side>.<type>`, lower case, dot separated. Reuse saas-tw's names where the meaning is the same (`nda.mutual_our_paper`, `nda.other`, `buy.contractor`, `marketing.publicity`, `legal.respond`, `advice.engage_external`); add new ones only for contracts this industry signs.
- A row with more than one decider names a `side` that has a `[thresholds.<side>]` table, and `len(deciders) == len(bands) + 1`. A row with one decider needs neither.
- `legal_role` is `none`, `review` or `consent`. Optional `[[risk_accept]]` tables as in saas-tw, with exposure tiers labelled `X0` to `X3` (never `T…`, which are routing tests).

**reserved.toml**: keys `R1` to `R6`, each with `label`, `enabled` and the numbers the item needs (0 means not set). Add at most two industry items, `S1` and `S2`. More than two turns every contract RED and gets bypassed.

**escalation.toml**: keep every `[triggers]` key from saas-tw. An industry may add at most three keys, in lower snake case, each explained in `matrix.md`, where every escalation condition names its key.

## Playbook rows

One `###` heading per row, with the same ids in both languages:

```
### <TYPE>-<DIM>-<NN> · <short title>
- dimension: <code from the dimension index, or —>
- position: what we ask for
- fallback: the most we give if they refuse
- walk_away: where we stop, or which reserved item it triggers
- why: plain words, for sales or purchasing
- law: <jurisdiction row id, e.g. TW-12, or —>
- state: template · source: <pack>@<version> · approved_by: — · date: —
```

Every row ships as `state: template`, never `proposed`, `observed` or `approved`: only the company can make a position its own. `<TYPE>` is a short code per contract type, listed in `playbook/README.md`. Dimension codes are the eighteen in saas-tw's `playbook/README.md`.

## Law rows

In `jurisdictions/<CODE>.md`, one `###` heading per point: `### TW-<NN> · <question>`, then `provision`, `failure_mode`, `source`, and `official_check: pending` or the date it was checked against the official text. Ids are shared across packs for the same jurisdiction: reuse an existing `TW-` id when the point is the same, and number new points from `TW-100` upward in steps that do not collide with other packs (trade-tw from 100, ecommerce-tw from 200, manufacturing-tw from 300). Cite the statute and article, or the case number. Where a pack builds on a government model contract (for example one published by the Executive Yuan or a ministry), name it, the issuing agency and its version date in `source`, and adapt it; do not copy it whole.

## Languages

The language of the governing law is the source; for Taiwan packs that is `zh-TW`. The `en/` tree is the same Taiwan-law content in English, with a "Jurisdiction swap" note where a reader elsewhere must substitute a legal point. Both trees must have the same files, the same number of headings per file, the same `{{fields}}` and the same TOML keys.

## Checks

```
python3 scripts/check_parity.py
python3 -m unittest discover -s tests
python3 scripts/build_packs.py
```

`tests/test_packs.py` checks every pack: same `decision_type` list and decider counts in both languages, threshold and decider counts match, every row ships unconfigured, every playbook row is `state: template`, no reserved keys beyond `R1`–`R6`, `S1`, `S2`, and the shipped pack routes RED until configured.

## Limits section

`PACK.md` ends with a section stating, in plain words: this is a starting point, not legal advice; statutes change, so check each `official_check: pending` row against the official text before relying on it; nothing counts until someone with authority in the company approves it.

## Packs

| Pack | Industry | Status |
|---|---|---|
| `saas-tw` | Taiwan B2B SaaS and software startups | 0.1.0 draft |
| `ecommerce-tw` | Taiwan e-commerce brands and online retail (own site, marketplaces, social and live-stream selling) | 0.1.0 draft |
| `trade-tw` | Taiwan import and export trading companies | 0.1.0 draft |
