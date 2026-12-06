Sent: 2026-12-06 04:30 ET (America/New_York)

# FDP-214 Invitation Maker — `invitation-card-maker`

Live URL: https://www.freedailypro.com/tool/invitation-card-maker
Category: Design & Marketing, clusters **C03 / C36**. Premium Application, 2 trial uses/day, $3 Day Pass, $9.99 monthly.
Test window: 6 Dec 2026, about 04:21–04:30 ET (America/New_York). Box clock is UTC; prefixes use TZ=America/New_York.
Guest only. No Admin, no payment completion, no API/MCP, no ad clicks. Owner name is not in this pack.

## What it is

A form-plus-preview **invitation card** with six occasion presets (Birthday, Wedding, Baby Shower, Anniversary, Graduation, Corporate Event). Each preset is a color gradient and an emoji, not a designed 5×7 template. The visitor edits headline, event title, message, a structured date and time, venue, RSVP line, optional phone, optional background photo (FileReader `data:` URL, `gateAtDownload`), and extra text or image blocks. A BrandBar can override the gradient. ProjectBar can seed the form from an event project, save/open a project file, and — when the project has guests — build one personalised card per guest (up to 300) as a ZIP, optionally with a signed door-pass QR (`FDP1.<tag>.<guestId>.<sig>`, HMAC in the project key, no name in the code, no third-party URL).

Exports: **Download PDF (A4)**, **Download as Image** (PNG), **Download as PDF (Letter)**, **Download print-shop PDF (0.125" bleed)** with a finished-width field (default 5 in), and **Download Calendar Reminder (.ics)** (floating local time, 2-hour block, `VALARM` `-P1D`). There is no JPG, no 5×7 / A6 / A5 / 4×6 preset, no 2-up / 4-up, and no drawn crop marks. Date on the card is always `toLocaleDateString("en-US", …)`. Time on the card is always 12-hour AM/PM. The card box on a 1440 px desktop is about **496×474 CSS px** (nearly square), so a 5 in trim width yields about **4.78 in** height, not 5×7.

The ICS button does not call `checkExport()` itself; `downloadBlob` still runs `withDownloadGate`, and at remain 0 the ICS path opened the cap (no file). PDF and PNG go through `checkExport` then `downloadBlob`, so they take the trial badge (`Created with FreeDailyPro.com`).

JS (live, 6 Dec 2026):

| File | bytes | sha256 |
|---|---:|---|
| `InvitationCardMaker-C367BVv8.js` | 18,202 | `36c95279288713a9597b1ae9e8f21c28bcc815a010d4206849b47ec44a33ed5b` |
| `printExport-Bmgx0nGg.js` | 3,574 | `b0ac79296c9e83ebb050f65be0e26eb4f6474237e57dbfbe34c0d334fe982808` |
| `PrintShopPdfButton-e74uI5wL.js` | 1,609 | `246fcc0de28603095782067e29ba357a6fc33e291efb62bfd21c3dd73f64533c` |
| `useExportGate-B_VUC0PF.js` | 415 | `2ec7b76fc7309d88f8f0abeff769c804a1fbbe1ad9091b9003a01f0ed999111f` |
| `eventSeed-Dlm7fdZl.js` | 588 | `01dce7589d53b6ea2949b283096659de49829bdedec0c3347736eeb7ed3e0bce` |
| `BrandBar-Dxo6Lc2Y.js` | 1,335 | `84472fffe5c6b4066ff8f29cedd41d4ae31b13bd98480af1636f73972b8a0340` |
| `ProjectBar-Dy50R5k-.js` | 48,851 | `e5b1fdbd07c5e05cae4676f729ea3abb33ba93e0dbb2bbb201dc634ef657fc3b` |

Shared with the C36 ladder (same content hashes / chunk names): `printExport` and `BrandBar` also load on banner-sign-maker and brochure-flyer-maker; `PrintShopPdfButton` + `useExportGate` also load on menu-card-maker; `eventSeed` also loads on brochure-flyer-maker (C03 hand-off); `ProjectBar` also loads on certificate-maker, label-sheet-maker, and name-badge-maker. `InvitationCardMaker-C367BVv8.js` is unique to this tool.

YouTube is listed in tools.csv and has a VideoObject: `https://www.youtube.com/watch?v=CHqcfo6aFyo`, title is the one tools.csv already flags (`video_title_has_free` = y; wording is in `cites/youtube-CHqcfo6aFyo-description.txt`), upload 30 Sep 2026, 124 seconds. The description invites people to try the tool and talks about daily uses with no account, and it does **not** state 2 uses/day or the $3 / $9.99 prices. A static iframe for the embed is in the page HTML; Playwright did not report a hydrated iframe after 2.8 s (thumbnail-first player is possible).

## Verdict

The form, six occasion looks, live preview, CJK / RTL / emoji / long text, client-side photo (0 POSTs carried the image or the event text), and the Premium cap on Download / ICS / Save project at remain 0 all work. An official Firefox **A4 PDF** was captured at remain 2 (386,361 bytes, sha256 `ab54246cb17b5e37602ad487502f719ead74938b51992526b9f5bae6edab54dc`): one A4 page, a raster card 2550×2436 px centered with a 0.5 in margin, Inter baked into the image, CJK and Arabic visible, date “Thursday, November 19, 2026” and “6:30 PM”. The trial line **“Created with FreeDailyPro.com”** sits on a dark pill at the **bottom-right of the page, outside the card**, and does not cover names or the RSVP line. Fitted width is about 7.27 in, so effective DPI is about **351** (the capture aims ~300 DPI at 8.5 in). This is a valid A4 sheet, not a standard 5×7 invitation with bleed or crop marks. PNG, Letter PDF, print-shop PDF, ICS, and same-file re-download are **UNVERIFIED-GATED** (a later Firefox window opened at 0; no further hunt).

Two P1 defects: (1) **Ctrl+P at 0 remaining does not open the cap dialog.** Playwright `page.pdf` (12,514 bytes, sha256 `3f7e75ba90c6e3a414eb7d2ebf3f47451b1a59c5978c019345f89e14172ebdc2`) extracts only “Today's trial uses are used up. Get a **$1** day pass at freedailypro.com to print this.” The tool also injects its own `@media print` rule that reveals `#invite-print-area`. The shared guard won in the Playwright print-media capture, and it quotes the Professional **$1**, not this tier’s **$3**. Download PDF / PNG / Letter / print-shop / ICS and Save project at 0 **do** open the cap and quote **$3 / $9.99**. (2) **YouTube title and description** still use the banned marketing word (tools.csv `video_title_has_free` = y) and talk about daily uses with no account, with no 2 uses/day and no $3 / $9.99. Exact wording is in `cites/youtube-CHqcfo6aFyo-description.txt`.

P2: the print-shop width field uses `parseFloat(width.replace(",", "."))`. `10-20` becomes **10** and is in range (at remain 0 the button opened the cap, with no “between 2 and 24” toast). `4.200` becomes 4.2 and is accepted. `1e9`, `49,99` (49.99), and `-1` are rejected by the 2–24 range. `7.5` is accepted. Date and time are locked to en-US 12-hour wording even though `/es` and `/fr` exist. No HEIC / large / low-res upload warning. Image upload is otherwise clean (data URL, 0 leaks).

No confirmed P0. Competitors (public pages, 2026): Canva’s invitation product uses 5×7 as the standard size (also 4×6 and 5.25×5.25), thousands of templates, print ordering, and share links; Greetings Island, Paperless Post, and Evite are send-and-track RSVP products (maps, plus-ones, capacity, reminders). This tool is a six-gradient card plus a matching .ics plus a guest-batch ZIP and a signed door-pass QR. Those last two are real, and they are why it should stay **separate** from `invitation-automator`, `calendar-invite-maker`, and `event-landing-page-generator` (C03 — distinct jobs; make the hand-offs explicit, as DUPLICATES.md already says). Whether six gradients and an almost-square card, without 5×7 presets or RSVP hosting, justify the Premium **$3 / $9.99** price is an **owner question**.

## GATED trial pool

Premium scope uses a `:premium` suffix. UTC usage day `2026-12-6`. Limit 2.

| Context | deviceId | remain UI | usageToday | allowed | evidence |
|---|---|---:|---:|---|---|
| desktop-1 Chromium | `469fdc23-f6bf-4da8-bdfb-0cc509252044:premium` | 0 | 2 | false | strip “Trial: 2 uses/day · 0 remaining today”; `usage.check` 200 `{"allowed":false,"usageToday":2,"limit":2,"isPro":false,"isAdmin":false,"tier":"premium"}` (batched `auth.me,usage.check,usage.check,admin.access`; the test did not call an admin API). A4 / PNG / Letter / print-shop / ICS and Save project each opened the cap; no file; no `usage.log`. |
| Firefox product check | `28a5902e-c5d2-4566-8af0-c87252682aaf:premium` | 2 | 0 | true | `usage.check` 200 `{"allowed":true,"usageToday":0,"limit":2,"isPro":false,"isAdmin":false,"tier":"premium"}`. Official A4 PDF saved (see Verdict). The window was closed after that one file; later formats were not taken here. |
| Firefox follow-up (not a new hunt) | `901618b0-acfc-480e-b23a-3900d466c336:premium` | 0 | 2 | false | same Premium denied body. Stopped; no further hunt. |
| locales / mobile | new ids | 0 (or n/a) | 2 | false | `/ar` is 404 (no usage record) |

2→1 in the Firefox visit and same-file re-download: **UNVERIFIED** (only one official file was taken before the window closed; the follow-up opened at 0). Download after Make in the same visit is intended and is not raised. PNG / Letter / print-shop / ICS official bytes: **UNVERIFIED-GATED**.

## Invitation-maker results

| Case | Expected | Live / source |
|---|---|---|
| Occasions | Wedding, birthday, baby shower, corporate, RSVP | **Six** presets: Birthday, Wedding, Baby Shower, Anniversary, Graduation, Corporate Event (gradient + emoji). RSVP is a text line (default uses `sarah@example.com` until edited), not a separate RSVP card. |
| Text, long / CJK / RTL / emoji | Visible, escaped | **PASS** in preview and in the official A4 PDF (`Maya Patel & 你好 🎉 عالم`). |
| Date / time / locale / TZ | 12/24 h, d/m vs m/d, named zones | **PARTIAL**. Card date is always en-US long form; time is always 12-hour AM/PM from a 24-hour input. ICS uses **floating local time** (intentional, documented in the tool and in the Automate blog) — no zone selector. For zoned events the sibling Calendar Invite Maker is the right tool. |
| Image upload | Privacy; large / HEIC / transparent / low-res warnings | Photo stays a client-side `data:` URL; 0 POSTs leaked the file or the card text. Transparent PNG applied as a background. **No** HEIC, size, or low-res warning (`accept="image/*"` only). |
| Fonts | Embedded / licensed | Preview uses **Inter** (site font, OFL). The official A4 PDF is a **raster** of the card plus a Helvetica-Bold trial badge — body text is not a selectable font subset. No font picker. |
| Export sizes / DPI | 5×7, A6, A5, 4×6, bleed, social/phone | Official A4: A4 page, ~351 DPI at the fitted size, almost-square card, 0.5 in margin, **no crop marks**, TrimBox = the full page. Print-shop path (source): 0.125 in bleed, TrimBox/BleedBox, default 5 in **width** and height from the preview aspect (~4.78 in) — not 5×7. No social-size presets. Official print-shop / PNG **GATED**. |
| Print at home 2-up / 4-up / crop marks | If offered, accurate | **Not offered.** |
| QR / RSVP link | Decode; no third-party leak | QR is only in the personalised batch, and only at export time (preview of the first guest has `qr: null`). Payload is a local `FDP1` pass, not a URL. Batch ZIP was not taken (remain / no guests in the official window). |
| Sharing | Share / link | “Share this tool” is present. No guest-facing invitation link (that job sits on Evite-class products or the event-page sibling). |
| Trial mark | Present on trial PDF/PNG; must not cover names | **PASS** on the official A4 (page corner, outside the card). Print-shop / PNG mark placement **UNVERIFIED-GATED**. |
| Typo set on `#trim-width` | Reject typo strings | **P2**: `10-20` accepted as 10; `4.200` as 4.2. `1e9`, `49,99`, `-1` rejected by the 2–24 range. `7.5` allowed. |
| Downloads / Save / ICS at 0 | Cap, $3 / $9.99 | **PASS** |
| Ctrl+P at 0 | Cap; print-guard must quote $3 | **FAIL / P1** — no cap; guard quotes **$1** |

## SEO, blog, locales, YouTube, mobile, competitors

Title: “Invitation Maker - Make an Invitation With Calendar File”. H1: “Invitation Maker — Make an Invitation With a Calendar File”. Canonical matches the slug. JSON-LD after hydrate: WebSite, Organization, SoftwareApplication, VideoObject, FAQPage, BreadcrumbList. Offer is **$9.99/month only**. One FAQ: the .ics / 1-day reminder — MATCH. hreflang: en, es, pt, fr, de, ja, hi, zh, ko, id, x-default (no `ar`). tools.csv output types are `ICS;PDF` (live also PNG, print-shop PDF, and a batch ZIP). `/blog/invitation-card-maker` (17 Oct 2026, workshop worked example, accurate about six presets, placeholders, and the calendar file) does **not** state 2 uses/day or $3 / $9.99. `/blog/automate-event-invite-card-calendar-and-page` correctly says this tool is Premium with **2 trial uses a day**, but does not name $3 / $9.99.

`/es` and `/fr` return 200, set `lang`, keep an English H1 (“Invitation Maker”) and English UI. `/ar` is 404. Mobile overflow: 320 = **16 px / 4** (Add Image Block, Feedback); 360 = **17 px / 3**; 390 = 0. axe desktop and 390: **0 violations**.

Keep #214 separate from invitation-automator (send/RSVP workspace), calendar-invite-maker (zoned .ics), and event-landing-page-generator (HTML page). Do not merge it into the other C36 print makers (business card, flyer, banner, menu, certificate, badge, label) — the invitation + calendar + guest-pass job is distinct.

## 22-check table

| # | Check | Result |
|---|---|---|
| 1 | Load / desktop | PASS |
| 2 | Core accuracy vs the tool’s own claims | PARTIAL (card + .ics + batch/QR claims are real; “print-ready” is an almost-square raster on A4 or a 5 in-wide bleed PDF, not a 5×7 suite) |
| 3 | Inputs / typo set | PARTIAL (`10-20` and `4.200` coerced on trim width; other typo values rejected or accepted correctly) |
| 4 | Output quality | PARTIAL (official A4 is a valid marked PDF with CJK/RTL; not 5×7; print-shop / PNG / ICS official files GATED) |
| 5 | Charging (one use per visit) | PARTIAL (all download buttons and Save cap at 0 with $3 / $9.99; 2→1 and same-file re-download UNVERIFIED; Download after Make not raised) |
| 6 | Cap at 0 including Ctrl+P | FAIL (downloads and Save cap; Ctrl+P has no dialog; print-guard quotes $1) |
| 7 | Privacy | PASS (0 leaks; QR is a local pass code, not a third-party URL) |
| 8 | Blog / FAQ examples | PARTIAL (FAQ accurate; own blog omits 2/day and prices; related Automate post has 2/day but not $3 / $9.99) |
| 9 | YouTube exists | PASS (VideoObject + watch URL `CHqcfo6aFyo`; embed hydration uncertain) |
| 10 | YouTube shows current capabilities | FAIL (title flagged `video_title_has_free`; description omits 2 uses/day and $3 / $9.99; file not pulled — no JS runtime) |
| 11 | Locales | PARTIAL (`/es` `/fr` 200, English H1 and en-US date/time; `/ar` 404) |
| 12 | Mobile 320 / 360 / 390 | PARTIAL (390 clean; 320 and 360 overflow on Add Image Block / Feedback) |
| 13 | axe | PASS (0 violations desktop and 390) |
| 14 | SEO / JSON-LD | PARTIAL (solid title/H1/canonical/VideoObject; Offer is $9.99/month only) |
| 15 | Storage / Save | PASS (Save project caps at 0; project is tab-local) |
| 16 | Share | PASS (Share this tool) |
| 17 | Downloads | PARTIAL (A4 official verified; other formats GATED; no 5×7 preset) |
| 18 | Usage count | PARTIAL (strip and `usage.check` agree; 2→1 UNVERIFIED) |
| 19 | Categorization / section | PASS (Design & Marketing, Premium, C03/C36) |
| 20 | Merge vs siblings | PASS — keep separate from automator, calendar-invite-maker, and event-landing-page-generator |
| 21 | Demand / usefulness / AI | PASS as a useful card+.ics tool. No AI design (enhancement only; owner question whether to add it) |
| 22 | Completeness vs top competitors / Premium price | PARTIAL — real .ics, bleed PDF, and guest-pass ZIP are deeper than a thin template; still far short of Canva 5×7 print or Evite/Paperless Post/Greetings Island RSVP hosting. Owner question: does this depth stay on the Premium $3 / $9.99 tier? |

## What Claude must do

1. **P1 — Ctrl+P and print-guard.** At 0 remaining, Ctrl+P must open the same cap dialog as Download / Save. The shared ToolPage print-guard must quote this tier’s **$3**, not **$1**. Watch the tool’s own `@media print` rule so it cannot reveal the card when the trial is used up.
2. **P1 — YouTube copy.** Update the title and description of `CHqcfo6aFyo` (see the cite file for the current wording, including the flagged title). State 2 trial uses/day and the $3 Day Pass / $9.99 monthly prices, and drop the banned marketing word.
3. After a remain ≥ 1 window, take official PNG, Letter PDF, print-shop PDF (check TrimBox, 0.125 in bleed, trial-mark placement on the trim), and .ics; confirm a same-file re-download in that visit does not take a second use. Do not treat a first Download after Make in the same visit as a bug. Validate the .ics: floating local `DTSTART`/`DTEND` (+2 h), `TRIGGER:-P1D`, escaped text.
4. P2 follow-ups in PRIORITIES.md (trim-width typo `10-20` / `4.200`, 5×7 and other standard sizes, crop marks / 2-up, blog and JSON-LD prices, catalog PNG, locales and en-US-only date, upload warnings, QR in the live preview).
