Sent: 2026-12-01 13:42 ET

# F5 — P3: Stale video, locales, overflow, accessibility, SEO chrome

**Severity: P3** for chrome and content drift, except the video mismatch is also check 12 **FAIL**.

## Video (check 12 FAIL)
Embedded walkthrough `O1dOYsmn8so`, 139 s, uploaded 2026-09-30, 0 views, title "How to Use Event Day-Of Schedule Builder – Free Step-by-Step Walkthrough" (the word in the public title is the site's; do not repeat it in new suggested copy).

Frames at 3s / 30s / 70s / 120s show an **older single-date UI**: "Event Date (optional)" `mm/dd/yyyy`, "Add Time Slot", rows of a time and a title only, Copy Schedule and Download Excel. No Day menu, no Add day, no room/presenter boxes, no overlap alert, no Import/Blank CSV, no Event project bar. The walkthrough itself enters "Guests arrive" at 12:00 and "Program starts" at **01:00**, then "Cleanup" at **05:00** — the #162 night-time pattern in the official video. The current tool is a multi-day Event Suite schedule with rooms, presenters, overlap warnings and CSV import. Update or replace the video.

## Locales and indexing
hreflang for en, es, pt, fr, de, ja, hi, zh, ko, id + x-default. **`/ar/tool/event-day-schedule` is 404** ("Hmm, we couldn't find that page"). Locale pages return 200 with English H1 and English form ("Event name", "Add session", "Copy schedule"). Chrome (breadcrumb, trial strip, some privacy chips) is translated (ko, id, es confirmed). `html lang` follows the path (es, ja, …); `/ar` is not in hreflang. ja desktop 1,369 px wide at a 1,366 px viewport (3 px overflow).

## Mobile overflow and layout
iPhone SE (320 px): page scrollWidth 329, culprit a full-width `button.inline-flex`. Side probe at 320/360 px: button overflow plus the 1,200 px YouTube iframe (same iframe pattern as other tools). 390 px and Pixel 7 / iPhone 14 Pro Max / iPads / desktop Chrome, Firefox and WebKit did not overflow. Ads were not clicked; no placement overlap with the session rows was recorded as a finding.

## Accessibility (axe)
- Desktop 1366×768: `label-content-name-mismatch` (serious, sample `.right-2`), `region` (moderate, sample `.hover\:opacity-90`). Same header-button pattern as #165.
- Pixel 7: `color-contrast` (serious, `.text-muted-foreground\/50`).

## SEO
Title, meta description, canonical, H1, FAQ / SoftwareApplication / VideoObject / Breadcrumb JSON-LD are present. OG image is the site default (`og-default.png`). One image with no alt. Keyword fit is good (event day-of schedule, rooms, presenters, Excel).

## Persistence notes (also check 13)
Sessions and the event name persist in the tab across reload (including the typo-clamped 23:59 rows). A new tab shows "My event" and an empty preview — sessionStorage, as disclosed. An added second day (2026-12-02) with only a blank 09:00 row was in the Day menu before reload and was gone after; empty days may not be stored. Odd Open: toast "Project opened. 5 entries could not be read."; valid "Ok" and CJK rows kept; `main` still present (no crash). Guest-pass key warning appears under the project bar on the sample, which is correct for an Event Suite project file.
