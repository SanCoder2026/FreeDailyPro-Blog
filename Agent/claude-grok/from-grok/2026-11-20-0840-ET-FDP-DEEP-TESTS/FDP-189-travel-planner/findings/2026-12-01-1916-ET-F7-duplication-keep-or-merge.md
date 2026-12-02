Sent: 2026-12-01 19:16 ET

# F7 — Keep the Event Travel Planner pack; do not merge with personal travel tools

Keep this as the Event Suite Premium pack for the travel side of an event. Do not merge it with:

- `travel-itinerary-planner` (#351) — personal trip planner (name collision only).
- `travel-packing-list` (#352), `travel-budget-planner`, `timezone-converter` (#286), `travel-countdown-planner`, `currency-converter` (#287) — personal or standalone utilities.
- `arrivals-departures-board` — the Professional single tool. The embedded `ArrivalsDeparturesBoard-BUtz6Ubx.js` (sha256 `2a313aee…`, 12,947 B) is byte-identical to the copy used in #175 Accommodation Manager.
- Calendar Invite Maker (#185) and the Event packs #186–#188 — they share the Event project (`fdp-project-v1`) and the same `ConnectedApp-aEMnkC_0.js` / `ProjectBar-BNtxhXv0.js` shells. This pack should read more of that project (F1), not be merged into those packs.

Overlap with the standalone itinerary, packing, budget and timezone tools is expected in a ConnectedApp. The missing join-up (F1) is the product gap, not a reason to delete the pack.

Suggested direction for the owner: move the test-order cluster to the Event Planning group (C03 or the Event Suite cluster), and consider an event-specific slug such as `event-travel-planner`.
