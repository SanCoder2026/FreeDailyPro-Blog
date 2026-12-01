Sent: 2026-12-01 15:43 ET

# F4 — Charging, FAQ and blog (P2)

## Charging (real, two guest profiles)

Official capture (unknown guest, strip started at 10):

| Action | Strip |
|---|---|
| Try a sample, Open project, Auto-seat | unchanged |
| PDF (`seating-plan.pdf`) | 10→9 |
| CSV | 9→8 |
| Re-download PDF | 8→7 |
| Copy (toast Copied, clipboard filled) | **7→7** |
| Find-your-table list (PDF) | 7→6 |
| Table cards with QR (PDF) | 6→5 |

DOM2 (fresh profile, `fdp-usage-v1` already present before Copy):

| Action | Strip |
|---|---|
| Typo, Open, Auto, over-capacity | unchanged |
| Copy | **10→9** (usageToday 0→1) |
| Save project (3,823-byte `{name}.fdp-project.json`, 12 table assignments) | **9→9** |

`useShareGate` sets `counted: known && !paid`, so Copy is uncharged for an unknown guest and charged once the usage record exists. Save on this page calls a direct blob download in `ProjectBar` (`Ie(new Blob(...))`), not the ToolPage helper that metered Save on #171 and #172. That is why Save is uncharged here.

Re-download costs a use (#162 pattern, reproduced). Preview of the form is uncharged. There is no per-format exception among the official PDF buttons: each click costs 1.

Cap dialog and Save/Copy at 0 uses were not reached (R1, R3, R4).

## FAQ and blog

Official guide `/blog/assign-guests-to-tables-seating-chart` is 200, dated 26 October 2026, and correctly describes this URL as a table planner, not a floor plan. It does **not** call this tool Premium, 2 uses/day, or "Copy not metered" (the #166–#170 blog slip is **not reproduced** for this slug). Footer wording "professional tools, premium applications" is generic.

Slips to fix:

- FAQ "Is this a floor plan? No… use the Booth Layout Planner." The Suite ribbon and the real layout sibling are **Event Seating & Floor Planner** (`/tool/seating-floor-planner`, Premium, 2 uses/day). Booth Layout Planner is a Trade Show tool (C02). The blog's "use booth layout tools instead" has the same miss.
- FAQ Limitations: "All tables have the same number of seats…" The live UI has **Different table sizes** (`sc-sizes`, placeholder `Head table=12, Table 5=6`).
- Unlinked slugs 404 (not linked from the tool): `/blog/seating-chart-planner`, `/blog/seating-chart`, `/blog/seating-floor-planner`, `/blog/event-seating`.

Who is seated, plus-ones, QR hash, in-browser import, and table-name normalisation ("3" / "table 3" → Table 3) in the FAQ match the live code.
