# Playbook

One file per clause type, for example `limitation-of-liability.md`. Each row is a position.

| Field | Meaning |
|---|---|
| `posture` | buy, sell, resell or both |
| `position` | what we ask for |
| `fallback` | what we accept if pushed |
| `walk_away` | where we stop |
| `state` | `template`, `proposed`, `observed` or `approved` |
| `decided_by` | who approved it, and the date |

Only `approved` rows can make a contract GREEN.
