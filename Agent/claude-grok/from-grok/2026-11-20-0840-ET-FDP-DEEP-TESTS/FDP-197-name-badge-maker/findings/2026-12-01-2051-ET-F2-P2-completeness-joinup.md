Sent: 2026-12-01 20:51 ET

# F2 — P2 sample, join-up, completeness

## Sample (live, 20:31 EST, uncharged)

Try a sample switched the project to **Sample offsite**. The default filter is “Confirmed and attended guests.” The counter read **5 badges, 1 sheet**. The eight-person sample list includes Sofia Rossi (invited), Chen Wei (waitlist) and Daniel Smith (declined); those three were not in the five. “Guests in my project (8)” was shown. This is consistent with `badgeData` (`coming` = confirmed or attended only).

Injecting `fdp-project-v1` before load showed 8 guests in sessionStorage but the counter stayed “0 badges” at 450 ms — the source had not yet switched to the project list (the first render uses typed names when `guests.length` is still 0). Use “Try a sample” or “Guests in my project” after load, once the page is responsive.

## Hand-off

Names come from Event project guests (same list as Guest List Tracker / Guest Manager #177) or a typed `Name | Organisation | Role` list. Typed badges get **no QR** (code and FAQ). Exhibitors from #195 are not read. The tool does not write winners or check-in back; door check lives in #177. `/tool/badge-pass-maker` 301s to `guest-manager`.

Reload persistence and Save project on this URL were not captured after the freeze (R2).

## Completeness (live UI at 20:31)

Present: project or typed names; filters (coming / not declined / all); Avery 5392 (Letter, 6-up, 4×3 in), Avery L7165 (A4, 8-up), custom grid with units; event name; band colour; centred or left text; walk-in blanks (capped at 500); start-at-badge; optional QR for project guests; optional outlines; on-page first-sheet preview; Make badges PDF; Test page; project bar and pass-key warning.

Not present (checked on the 20:31 page, not assumed): logo or photo upload, front/back duplex, CSV import of names, ribbons beyond the colour band, official PNG or Copy of the sheet.
