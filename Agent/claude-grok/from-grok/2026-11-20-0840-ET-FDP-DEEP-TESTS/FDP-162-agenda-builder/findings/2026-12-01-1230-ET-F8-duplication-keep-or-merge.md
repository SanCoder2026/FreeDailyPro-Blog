Sent: 2026-12-01 12:31 ET

# F8 · Duplication, keep or merge, Event Suite fit · 2026-12-01 12:30 ET

**C01 cluster (site map):**
- Four Professional schedule makers share one project: Event Checklist & Timeline Planner, Event Day-Of Schedule, Agenda Builder, Run-of-Show Cue Sheet.
- The Event Suite Premium app **Event Program & Show-Day Planner** (`programme-show-day-planner`; the old `agenda-cue-sheet-builder` slug 301s to it) prints the same guest programme and a crew cue sheet.
- The site's own blog post calls Agenda Builder its "Printed agenda" step.
- Agenda Builder's PDF module (`programmePdf`) also holds the run-of-show/cue-sheet builder, so the code is already shared.

| sibling | overlap | verdict |
|---|---|---|
| Event Day-Of Schedule | builds the sessions this tool prints | keep both; one is the editor, this is the printout |
| Run-of-Show Cue Sheet | same sessions, crew view | keep |
| Program & Show-Day Planner (Event Suite) | guest programme + cue sheet + stage timer | the full version; this page should say so plainly |
| Event Checklist & Timeline Planner | planning tasks, not the day's programme | keep |
| Calendar Invite Maker | .ics for the same sessions | listed in related tools; add a direct .ics button |
| Name Badge / Guest List / Invitation / Certificate | same project | — |
| meeting-agenda, meeting-minutes, itinerary, timeline-maker, conference-schedule, workshop-planner | 404 | gap (F2, Q2) |

**Verdict:**
- Keep it as the Professional "printed programme" entry point. It already sits inside the Event Suite project flow; no separate merge is needed.
- Do not fold the page away: it is the SEO door for "agenda" searches.
- Either add a meeting-agenda mode, or rename the H1 to "Event Programme / Agenda Builder" so meeting searchers are not misled (Q2).
