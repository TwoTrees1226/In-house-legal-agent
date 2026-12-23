Adapted from Anthropic claude-for-legal commercial-legal/renewal-tracker and commercial-legal/renewal-watcher (Apache-2.0). Changes: dates live in the room's fixed register columns instead of a separate renewal file, no scheduled agent posts anywhere, and the business-day and delivery-time checks are applied when answering because the register has no columns for them.

# Renewal and notice dates

Read when extracting a term, renewal or notice clause, and every time you answer "what is due" with a notice date in it.

A renewal is a notice date, not an end date. The useful line is "Tell them by 1 March, or it renews for a year at their new price."

## 1. Extracting

For each contract with a term end or auto-renewal, the register row needs:

- `end_date`: the end of the **current** term.
- `notice_days`: the notice period the clause states, unchanged.
- `recurrence`: the renewal period, for example `auto-renew 12 months`.
- `obligation`: one plain sentence that also states the notice method and any timing rule, for example "Give written notice of non-renewal by registered mail; notice is effective on receipt".
- `source_clause`: the clause, so anyone can check.

Look for the details that move the real deadline:

- **Method:** email, the vendor's portal, a letter, registered post, a specific address or person.
- **When notice counts:** on sending, on receipt, or "deemed received" after so many days.
- **Day counting:** calendar days or business days, and the time of day if stated.
- **Price on renewal:** same, capped, or "then-current list price". Uncapped renewal pricing is worth noting in `obligation`, because the decision to renew is the moment of leverage.

If the contract does not state a date, write `unknown` and say what is missing. Never guess.

## 2. Answering

`scripts/ics.py` gives `act_by = due date minus notice_days`, nearest first. The script does not adjust for weekends, holidays or delivery time, so before you tell anyone that date, adjust it by hand and show both:

1. **Weekends and holidays.** If `act_by` falls on a weekend or a public holiday in the place the notice must arrive (normally the governing-law jurisdiction or the recipient's address), move it **back** to the previous business day. Never forward. If you do not know that place's holiday calendar, say so.
2. **Delivery time.** If notice counts on receipt and must go by post or courier, the send-by date is earlier: allow for delivery and say how many days you allowed. Email or a portal needs no allowance unless the contract says otherwise.
3. **The contract's own rule** on business days or deemed receipt overrides both defaults. Say which rule you applied.

Write the result as: send by [date], because notice must arrive by [date], because the term ends on [date]. Mark computed dates `[computed, check against clause X]`.

Group the answer by how soon the send-by date is. The bands do not overlap:

- **0 to 13 days** (including today): act now; name the owner.
- **14 to 44 days**: decide this month.
- **45 to 89 days**: on the horizon.

If nothing is due in the window, say so in one line, so the person knows the check ran.

For each item, give the owner from the register and the one question they must answer: keep, cancel, or renegotiate. Where renewal pricing is uncapped, suggest getting an alternative quote before the window closes.

## 3. After a renewal happens

When an auto-renewal passes with no notice given, the register is now wrong. Propose, and write once the person confirms:

- On the same terms: move `end_date` forward by the renewal period and keep the row open, so the next notice date is computed from the new end.
- On different terms (a new price, a new term, new online terms incorporated by reference): treat it as a new contract and send it to `triage`.

A register that does not roll forward is right only once.

## 4. Missed windows

If a send-by date has passed with no recorded notice, report it separately, first, with what is still possible:

- Ask the other side for a late cancellation. It rarely works but costs little.
- Check other exits: termination for convenience, termination for their breach, a change of control.
- Accept the renewal, and record next year's notice date now.

Which to choose is the owner's or the decider's call.

## 5. Acting on a renewal

Sending a notice of non-renewal, letting a renewal run, or signing a renewal form commits the company. Prepare the notice text and the facts; the person with authority under `authority.toml` decides and sends it. Before that decision, give them a short brief: counterparty, current term end, send-by date, renewal price, what happens if we do nothing, and alternatives if known.

If the notice letter itself is a position in a dispute (for example, it terminates for their breach), it is not a renewal step: send it to `requests` and the escalation lookup.

