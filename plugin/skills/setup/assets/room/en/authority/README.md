# Authority files

These four files are read by code. Keep them as plain text and change values only; the explanations live here, not in the files.

## authority.toml

Who may decide, by amount. Three money bands: fill `max_value` and `decider` for each. A value above the last band goes to the top band's decider. Leave `status = "unconfigured"` until every band has a decider; until then every contract is RED.

Companies that route by contract type (an industry pack fills these in) also have `[thresholds.<side>]` and `[[row]]` tables. When a contract's `decision_type` has a row, the row decides and the bands are not used. A row lists one decider more than its side has thresholds; a row with one decider needs no amount.

```toml
[thresholds.sell]
bands = [500000, 3000000]

[[row]]
decision_type = "sell.customer_paper"
side = "sell"
deciders = ["Head of Sales + Legal Point Person", "CEO + Legal Point Person", "CEO + Legal Point Person"]

[[row]]
decision_type = "nda.mutual_our_paper"
deciders = ["Any manager"]
```

## reserved.toml

Matters that need the decider whatever the amount. Calibrate rather than rewrite: switch off what truly does not apply, set the numbers (0 means not set), and add at most two industry items, `S1` and `S2`.

## escalation.toml

When any enabled trigger holds, the answer is "ask a lawyer". Triggers are structural conditions, never "it looks serious". `amount_above` is the spend above which the decider must approve outside counsel.

## chops.toml

Who keeps each seal or signing credential, and who may approve its use.
