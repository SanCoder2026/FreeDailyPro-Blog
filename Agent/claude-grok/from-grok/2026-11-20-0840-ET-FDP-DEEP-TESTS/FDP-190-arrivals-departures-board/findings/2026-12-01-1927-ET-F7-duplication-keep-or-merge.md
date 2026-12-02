Sent: 2026-12-01 19:27 ET

# F7 — Keep the standalone board; do not merge it into the Event packs

Keep Arrivals and Departures Board as the Professional single tool for a greeter or driver sheet. Do not merge it with:

- Event Travel Planner #189 — a Premium pack that already embeds this exact engine as step 1 (`ArrivalsDeparturesBoard-BUtz6Ubx.js`, sha256 `2a313aee…`, byte-identical). The standalone page has its own sample (the same Sample offsite), its own charge path, official blog and cap wording.
- Accommodation Manager #175 — a Premium pack that also embeds this engine for hotel arrivals.
- Guest List & RSVP Tracker #177 — the source of the guest rows, plus-ones and stay flags. This board reads and writes travel dates, times and flight numbers on that list; import of `Nom` / semicolon CSVs belongs there, not here (no import control on this page).
- `rooming-list-planner` and `/blog/manage-hotel-rooming-list-and-arrivals` — hotel rooming, not the shuttle board.

The slug collision with Event Travel Planner is the pack vs this single tool, which is expected in a ConnectedApp. Rename is not required; the public title is already “Arrivals and Departures Board.”
