Sent: 2026-12-01 16:15 ET

# F4 — Charging (partly verified) and blogs

## Official charging, first session (16:01 ET, America/New_York)

Opened at **2 remaining**. All of the following are live strip readings on this Premium page:

| Action | Strip |
|---|---|
| Open + Try a sample + walk all four steps | 2 remaining (uncharged) |
| Rooming CSV template | 2→2 (`{ free: true }`) |
| Rooming list PDF | 2→1 |
| Arrivals and departures PDF | 1→0 |
| Copy block request (clipboard succeeded, unknown trial guest) | 0→0 |
| Save project | 0→0, no file, cap dialog |

Cap dialog title: "Today's trial uses are done." Body includes that today's 2 Premium trial uses are shared by all Premium Applications, Monthly pass $9.99/month, Day Pass $3, and that either pass "unlocks every Professional Tool and removes the 'Created with FreeDailyPro.com' mark." Workflow Products note is present. Prices match the strip.

Quick Buy (later context already at 0): dialog "Premium Day Pass, $3", email field (placeholder you@example.com), "Continue to payment" and "Already have an account? Sign in first." Stopped there. No card field was shown.

Code (not all spent live): Guest Download CSV / Download Excel and Labels "Make labels PDF" call `logUsageNow`. Rooming CSV/PDF call `checkExport`. Copy (block request and arrivals Copy) uses `gateShare` (`counted: known && !paid`). Project "Save project" uses the ToolPage download helper **without** `{ free: true }`, so it is meant to charge when uses remain; at 0 it showed the cap. Guest "Get a blank CSV" also calls the helper without `{ free: true }` — likely metered, **not clicked** (R4). Label test PDF likewise has no `free: true` (R4).

A later fresh context opened at **0 remaining**, so labels PDF, rooming CSV, guest Excel, re-download and Save-with-uses are **UNVERIFIED-GATED**. FAQ: "Each export counts one usage, the same as using the single tool. Browsing and editing do not." That matched everything that was clicked.

The Professional pool stayed separate: Guest List Tracker and Rooming List Planner showed 10 remaining in the same browser tab after this Premium pool was already 0.

## Blogs and FAQ

404: `/blog/accommodation-manager`, `/blog/event-hotel-and-rooming-manager`, `/blog/event-hotel-rooming-manager`, `/blog/hotel-rooming-manager`, `/blog/rooming-list-planner`, `/blog/arrivals-and-departures`, `/blog/arrivals-departures-board`, `/blog/hotel-block-request`, `/blog/event-hotel-block`.

200: `/blog/manage-hotel-rooming-list-and-arrivals` — the right topic. It correctly names Accommodation Manager / Event Hotel & Rooming Manager as a Premium Application with **2 trial uses a day**, and says each CSV, PDF or label download inside a step counts as one usage, **and copying the block request is not metered.** Live, Copy was unmetered for an unknown guest even at 0 remaining. Whether Copy is metered for a **known** unpaid guest is UNVERIFIED (R3). On Professional #171, a successful Copy *was* metered in a later context.

The worked sample in that guide still describes Fatima as missing, with two warnings, then "press add-rooms." The live sample already includes Fatima (4 room bookings, empty warnings, 3 rooms / 5 room nights). Same stale paragraph noted in #171.

FAQ on this page is otherwise accurate on uses, sample, tab storage and "each export counts one." It does not mention that Save is an export. "Nothing is uploaded or stored by the site" matched this log for project data; standard analytics still fire.

## Suggested direction

Refresh the sample walkthrough. If Copy should stay unmetered only for unknown guests, say so. Mark Save as an export in the FAQ, or pass `{ free: true }` if it should not cost a use. Publish or drop the 404 slugs. Do not use the word "free" in new copy.
