Sent: 2026-12-01 15:01 ET

# F4 — Charging (verified) and blogs

## Charging, first capture session (14:50–14:51 ET)

| Action | Strip |
|---|---|
| Open + Try a sample + two Add room | 10 remaining (uncharged) |
| PDF | 10→9 |
| CSV | 9→8 |
| PDF again | 8→7 |
| Copy without clipboard permission | 7→7, "Couldn't copy." (no charge if the copy fails) |
| CSV template | 7→7 |

A later fresh context opened at 10 remaining (the pool flickered / new guest profile). Copy with clipboard permission: toast "Copied", **10→9**.

Code: PDF and CSV use `checkExport`; Copy uses `gateShare` and charges only after a successful copy; CSV template downloads with `{ free: !0 }`. Add, Import and Add-from-guests do not call the gate.

Save was not spent. Rooms already live in the Event project, so a successful Save should keep them; confirm the charge in RERUN R6.

## Blogs

404: `/blog/rooming-list-planner`, `/blog/hotel-rooming-list`, `/blog/event-hotel-rooming`, `/blog/accommodation-manager`.

200: `/blog/manage-hotel-rooming-list-and-arrivals` — the right topic, and it correctly names the Rooming list step as Rooming List Planner. Issues: the worked sample still describes Fatima as missing (live sample already includes her, with empty warnings and 3 rooms / 5 room nights). Charging: "Accommodation Manager is a Premium Application with 2 trial uses a day… each CSV, PDF or label download inside a step counts as one usage, **and copying the block request is not metered.**" That is about the Premium app. On this Professional page, Copy **is** metered.

## Suggested direction

Refresh the sample walkthrough. If this Professional page links the guide, say that Copy, CSV and PDF here each count as one Professional trial use. Publish or drop the 404 slugs. Do not use the word "free" in new copy.
