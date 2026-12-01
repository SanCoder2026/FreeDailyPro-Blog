Sent: 2026-12-01 17:25 ET

# F2 — Completeness, default dates and roll-up (P2)

Independent timeline (sample project, verified):

| Day | Session | Start–end | Duration | Gap after |
|---|---|---|---|---|
| 2026-11-13 | Welcome and goals (Main hall, Maya Patel) | 09:00–09:30 | 30 | 15 min |
| 2026-11-13 | Roadmap workshop (Room A, Lukas Meyer) | 09:45–11:30 | 105 | 90 min (long if flag is 60) |
| 2026-11-13 | Customer panel (Main hall) | 13:00–14:00 | 60 | 300 min (long) |
| 2026-11-13 | Team dinner (Terrace) | 19:00, no end | — | — |
| 2026-11-14 | Planning sprint (Room A) | 09:30–12:00 | 150 | 0 |
| 2026-11-14 | Wrap-up (Main hall) | 12:00–12:30 | 30 | — |

Cue tiles on the sample: 6 items, 0 overlaps, 2 long gaps, "1 item has no end time, so no length is shown." Matches.

Catering (Seated meal, 50 people, 0 children, 3 hours, 10% extra, 60% alcohol) matches the engine: starters/mains/desserts 55 portions, bread 83, water 55 L (0.5 + 0.25×2 extra hours), soft 33 L, wine 132 drinks, coffee 55 cups. Zero people → 0 quantities, no Infinity/NaN. `4.2` people rounds up to 5 (6 portions). `1e9` is clamped at 100,000.

Gaps vs a real programme / run-of-show tool:
- Checklist Event type Wedding, Event date **2027-03-01**, while the sample event is 13 November 2026. Sample tasks are dated 23 Oct / 30 Oct / 6 Nov 2026 (countdown from 13 Nov) and show 33% done, 2 open, 2 overdue on 1 Dec 2026.
- Catering People stays at 50 until "Use my guest list (5 confirmed, with plus-ones)" is clicked. The step chip shows 8 guests (full list, including invited/waitlist/declined).
- Catering amounts are not stored in the shared project object (`fdp-project-v1` has guests, sessions, tasks, vendors, quotes, expenses, rooms, budgets, exhibitors — no catering key).
- "Type it here" cue day defaulted to today (1 Dec 2026), not 13 Nov.
- Overnight end times are errors, not next-day.
- No ICS, no Word, no email/share link, no large-print crew mode, no on-page parsed cue table (typed lines are a textarea).
- Stage timer "Use my agenda (6 sessions)" loaded Welcome / Planning / 30 min and was uncharged at 0. Default display before that click was 10:00.

Fix: bind the checklist event date to the schedule; offer to apply the confirmed guest count (and say how plus-ones are counted); store catering in the project; default typed cue days to the event day; allow a next-day end; add ICS or point clearly to Calendar Invite Maker.
