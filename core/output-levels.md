# Output levels

Every answer opens with one of four levels, in plain words, before any detail. The level comes from `scripts/route.py` (or `references/routing.md` when code cannot run). It never comes from how serious the clauses look to you.

1. **You can decide this.** GREEN: inside the asker's band and every material point covered by an `approved` position.
2. **Decide with these facts.** YELLOW, or RED with no escalation. Give the options, the consequence of each, and who must decide. One decision per turn.
3. **Check with legal before deciding.** An escalation trigger routed to `legal` fired. The business still decides, but only after the room's legal contact (`room.toml` `[legal_contact]`) has looked. Write a short check request: the point, the quoted clause, the options, and the one question for them. Do not move the point to "decided" until their answer is recorded.
4. **Ask a lawyer.** An escalation trigger routed to `lawyer` fired, or the user asked. Stop work on that point. Write the lawyer brief: what the matter is, the facts in date order, the deadline, three questions to ask, what not to do meanwhile, and the budget line from `room.toml`.

A trigger routed to `advise` does not change the level. Add one line after the answer: "Worth a quick check with <legal contact or lawyer>: <why>." The person may skip it.

`route.py` returns `escalation.route`, `escalation.to` and the triggers by route. When it notes "no legal contact on file", say that the point went to a lawyer because nobody inside checks legal matters, and that naming a legal contact in `setup` would send such points to them.

Never write "you can sign", "no lawyer needed" or "this is standard". Write who may decide.

Every output also carries, at the end:
- `Colour:` the colour and the test that set it, e.g. `RED, T1, R2 cross-border personal data`.
- `Coverage:` what you read in full, what you only skimmed, what you did not have (a parent agreement, an incorporated document).
- `Decided by:` the person who decided, or `pending`.
