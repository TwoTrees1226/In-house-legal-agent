# Routing

Read at triage step 5. `scripts/route.py` implements this table; use it by hand only when code cannot run.

## Findings JSON

```json
{
  "contract_type": "msa",
  "decision_type": "sell.customer_paper",
  "value": 800000,
  "reserved_triggers": ["R2"],
  "escalation_triggers": ["litigation_or_threat"],
  "material_dimensions": ["liability", "ip"],
  "positions": {"liability": "approved", "ip": "template"},
  "unevaluated": []
}
```

`value` is `null` when unknown. `decision_type` is optional; it matters only when `authority.toml` has `[[row]]` entries (an industry pack sets these). Then the row for that type names the decider, using `[thresholds.<side>]` for the amount. A row with one decider needs no amount. Trigger names come from `authority/reserved.toml` and `authority/escalation.toml`.

## Order of tests

The colour starts RED and only tests that ran can lower it.

| Test | Fires when | Result |
|---|---|---|
| E | an enabled escalation trigger is present, value is above `amount_above` or `check_with_legal_above`, or a test is `unevaluated` and `could_not_evaluate` is on | RED; level 4 "ask a lawyer" for triggers routed to `lawyer`, level 3 "check with legal" for `legal`; `advise` triggers change nothing but are returned |
| T0 | `authority.toml` is unconfigured or a band has no decider | RED (not set up) |
| T1 | an enabled reserved trigger R1–R5 is present | RED; reserved decider joins |
| T2 | value is unknown, the type's thresholds are unset, or no row or band applies | RED; otherwise the row's or band's decider joins |
| T4 | a material dimension has no `approved` position | YELLOW in light mode; RED in full mode when R6 is on |
| listed in `unevaluated` | a test could not run | RED |
| none | — | GREEN |

The worst colour wins. Report the test that set it.

## What the script returns

Besides `colour`, `set_by`, `level` and `deciders`, `route.py` returns `escalation`: `null` when no trigger fired, otherwise `{route, to, triggers}` where `route` is `lawyer`, `legal` or `advise`, `to` is the lawyer or legal contact from `room.toml`, and `triggers` lists the fired triggers by route. `note: "no legal contact on file"` means `legal` triggers were sent to the `fallback` route.
