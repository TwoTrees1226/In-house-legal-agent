# Reminders

Read when setting up reminders (setup step 3), when someone asks to be reminded, and when a weekly check runs.

The plugin never sends anything by itself. Reminders reach people inside the company through their own calendar or a check they schedule. Notices to a counterparty are always drafted for a person to send.

## 1. How the dates are computed

`scripts/ics.py --room <room>` reads `obligations/register.csv`, `obligations/holidays.csv` and `room.toml` `[reminders]`.

- The act-by date is the due date, or the end date minus `notice_days`.
- An act-by date on a weekend or a listed holiday moves **back** to the previous business day. The output shows `act_by_unadjusted` when it moved.
- Delivery time is not added. If notice counts on receipt and goes by post, move the date back by hand as `renewal-dates.md` says.
- `holidays.csv` ships empty. Fill it once a year from the official calendar of the place notices must reach (for Taiwan, the Directorate-General of Personnel Administration's annual office calendar). The digest says when a year is missing.

## 2. Three ways to be reminded

Offer these at setup; record the choice in `[reminders] method`.

| Method | How | Good for |
|---|---|---|
| `calendar_file` | `ics.py --room <room> --out <room>/obligations/reminders.ics`; each person imports it into their calendar. Each event is on the act-by date with alarms `lead_days` before (default 14, 3 and the day itself). Re-importing updates events, because each has a stable ID. `--owner "<role>"` writes one file per owner. | teams that live in a calendar |
| `weekly_check` | A scheduled run, on `weekly_day`, of `ics.py --room <room> --digest --days 90`, shown to the person who set it up. Use the Claude app's scheduled tasks where available, or a cron or Task Scheduler entry on a computer that can reach the room. | a single decider |
| `both` | both of the above | most companies |

`none` is allowed. Say once that nothing will remind them, and that `obligations` answers "what is due" whenever asked.

After each new signed contract, regenerate `reminders.ics` and say that it must be imported again.

## 3. The digest

`--digest` prints, nearest first: overdue, act now (0 to 13 days), decide this month (14 to 44), on the horizon (45 to 89), and rows with no date. Then "Room upkeep":

- a year with no holidays listed;
- `review_authority_by` passed: the authority files are due for a yearly check, because people and limits change;
- register rows with no date.

Show the digest as it is, then add the one decision each "act now" item needs. Ask nothing about items further out.

## 4. Beyond contracts

Anything with a date that matters goes in the register, so it reaches the same reminders: a request's response deadline (`requests` step 2), a policy's review date, an insurance renewal, a licence or registration renewal. One register, one set of reminders.
