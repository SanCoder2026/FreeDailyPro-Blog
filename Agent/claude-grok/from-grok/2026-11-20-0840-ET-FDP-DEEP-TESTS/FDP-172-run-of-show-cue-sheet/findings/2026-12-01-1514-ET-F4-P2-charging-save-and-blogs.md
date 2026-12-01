Sent: 2026-12-01 15:15 ET

# F4 (P2) — Save project costs a use; re-download costs a use; blog/video tier mistakes

## Charging (real, two guest profiles, 15:03–15:09 ET)

| Action | Uses |
|---|---|
| Try a sample | uncharged (10→10) |
| Empty "Download cue sheet (PDF)" ("Add at least one item first.") | uncharged |
| Open project, type programme, typo in the gap box | uncharged |
| Download cue sheet (PDF) | **1 use** (10→9, 9→8 in the other profile) |
| Re-download the same PDF | **1 use** (8→7) — #162 pattern |
| **Save project** (`.fdp-project.json`) | **1 use** (9→8 in the DOM profile) |
| Copy / CSV / Excel / Word / preview | N/A — no such buttons |

`ProjectBar` Save calls ToolPage `xt` / `d` as `Ie(blob, filename)` with **no** `{ free: true }`. That helper gates on `Ea` unless `n?.free` is set (CSV templates on other pages pass `{ free: !0 }`). So a project backup, which the pass-key note tells the user to keep, spends a trial use. The JSON is not the cue sheet. Suggested change: call the helper with `{ free: true }` for Save project, or use a raw download.

There is no Copy on this page, so the #164/#167 "Copy charged after success" pattern is N/A here. Cap dialog was not reached (uses remained). Sign-in mark exemption UNVERIFIED.

## Blog, FAQ, video
The page links `/blog/build-run-of-show-cue-sheet-and-timer` (200). That guide correctly says Agenda Builder, Run of Show Cue Sheet and the timer are Professional Tools with 10 trial uses a day, and that PDF downloads count. It wrongly says **"Programme and Show-Day Planner and Event Day Schedule are Premium Applications, with 2 trial uses a day."** Live Event Day-Of Schedule Builder is a **Professional Tool, 10 uses/day**, with an Event Suite ribbon. The Premium app is Event Program & Show-Day Planner (2 uses/day). `/blog/run-of-show-cue-sheet` and `/blog/run-of-show` 404; they are not linked from this page.

FAQ and About are accurate: notes from session Notes, overlaps/gaps/no-end, in-browser, not a guest programme (use Agenda Builder), no live countdown. Privacy: "nothing is uploaded or kept" matches this log (no marker POST; project in `sessionStorage` `fdp-project-v1`; usage in `localStorage` `fdp-usage-v1`).

YouTube: this page has **no** tool walkthrough embed, only the channel footer. A related video [ftxWU0iX-QA](https://www.youtube.com/watch?v=ftxWU0iX-QA) (8 Nov 2026, 68s), "How to Plan an Event Schedule, Agenda and Cue Sheet with Agenda and Cue Sheet Builder", points at `/tool/agenda-cue-sheet-builder` (301 to the Premium planner) and says **"two trial uses every day"** and "the next free tool." That is the Premium combined product, not this Professional page.

## Suggested change
Uncharge Save project. Mention in the guide that re-downloading the PDF costs another use. Correct the Event Day Schedule tier in the official guide. Add or retitle a walkthrough for `/tool/run-of-show-cue-sheet` (10 uses, this URL). In suggested visible copy, do not use the word "free."
