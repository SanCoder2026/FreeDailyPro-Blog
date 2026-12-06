Sent: 2026-12-06 07:16 ET

# REPORT — #234 Printable Planner and Calendar Maker

Sent: 2026-12-06 07:15 ET (America/New_York)

Live URL: https://www.freedailypro.com/tool/printable-planner-maker
Live tier (verified): Premium. Strip: “2 trial uses a day · $3 day pass or $9.99 a month.” `usage.check` on the primary context: `tier: "premium"`, `limit: 2`, `usageToday: 2`, `allowed: false`, `remain: 0`, device `79a93d25-adf4-419f-9802-b7d3345b76d8`. Matches TEST-ORDER (Premium, Design & Marketing, C43). JSON-LD Offer lists only $9.99 (P2).

## Intent

A guest should set a planner kind, dates, paper and colour, see an honest preview of what will print, and download a Letter or A4 PDF — and should feel moved to buy a $3 day pass or $9.99 month when the two daily trial uses are gone. Viewing results is supposed to count like Copy.

## What the live page actually is

A client-side PDF planner (pdf-lib + TextKit), session key `fdp-planner`.

- Kinds: monthly calendar, weekly planner, undated weekly, habit tracker, teacher planner (roster + weekly lesson grids).
- Live page counts: monthly 12 months → 12 pages; weekly 12 months → 52 pages; undated 12 weeks → 12 pages; habit 12 months → 12 pages; teacher 12 weeks → 13 pages (roster + weeks).
- Paper: US Letter 612×792 pt and A4 595.28×841.89 pt, landscape or portrait (`src/docKit.ts` `PAPER`). official/paper-sizes.md.
- Week start Sunday or Monday (the PDF uses `weekdayNames`; the on-page monthly sample does not — P2).
- Months 1–24, undated weeks 1–60, teacher weeks 1–52, students 5–40, year 2000–2100. Default year is 2027 in December 2026 (`yearNow + 1` when the month is after September).
- BrandBar applies primary colour and, if the title is empty, the brand name. IDENTICAL BrandBar-CqBQs4X6.js (SHA256 `29cc92931019bcedf4ddf38961f9b37a0f554bb42cfec91285624145058abd66`).
- Download goes through `useExportGate` then `saveBlob` / `downloadBlob`. Success toast is “Planner downloaded (N pages)”. At remain 0 the cap opens first and that toast does not fire.
- Monthly sample is an HTML date table, not a full-page PDF preview. Other kinds show only the page count.

`coverCanvas` and `printExport` are not on this page. `useExportGate-DHT3Xr26.js` and `ToolPage-ByJS9sYt.js` are IDENTICAL to #228–#233. Wrapper `PlannerMaker-BOz1o5sT.js` SHA256 `9c03ec495a99188d41b4cdbfbddeb58c52254c3273fa14519092caa195dac2cb` is unique.

## GATED usage

Official PDF downloads, trial-mark placement, one-use-per-visit and same-file re-download were not run.

Hunt (5 contexts, all remain 0, tier premium, limit 2):

| i | deviceId | remain |
|---|---|---|
| primary | 79a93d25-adf4-419f-9802-b7d3345b76d8 | 0 |
| 0 | d80f3612-516b-4c0c-8ac6-163b011e5bb4 | 0 |
| 1 | 09a61c17-87b8-4c89-abe7-4e090fbb3200 | 0 |
| 2 | a671c93c-4e30-4d7c-b48e-6d35245135e0 | 0 |
| 3 | 3e27118e-5a83-4374-83c6-ca2eaf80a110 | 0 |
| 4 | 416ac5fc-16f6-44bd-bd23-017a95802424 | 0 |

Firefox preview context: `8321efa6-6286-42b2-976f-b167bc4bdc6e` (also 0).

## Findings (P0 first)

No P0.

P1 — Cross-tool (a) Ctrl+P at 0 and (b) print guard quotes $1 on a Premium page that must quote $3. See FIXES #1–#2.

P2 — Results at 0: the monthly date grid and the page-count line are visible without a use. Not a full-resolution PDF, so P2 not P1 (Oct 30 / filing rule). Download PDF is correctly gated and does not toast under the cap. See FIXES #3.

P2 — Monday-start sample keeps Sunday headers and a “Sunday-start preview” caption, so dates sit under the wrong labels. The PDF path uses `weekdayNames`. See FIXES #4.

P2 — Typo set: `1e9` accepted then clamped on year / months / weeks / students. See FIXES #5.

P2 — /es untranslated; incomplete hreflang; JSON-LD Offer is only $9.99; 9 px / 17 px overflow at 320 / 360; no blog and no YouTube. See FIXES #6–#9.

What worked: five kinds and honest page counts; leap-year and weekday maths in `monthGrid` (analysis/calendar-math.json: 1 Jan 2027 is Friday; Feb 2028 has 29 days); Letter/A4 sizes in source match the FAQ; BrandBar present; privacy claim matches the network trace; FAQ/Details are accurate (no holidays, English month names, print at actual size); no banned-word flags; desktop and 390 axe 0 serious/critical; cap dialog prices are correct; Firefox sample matches Chromium.

## Completeness, C43, Premium depth

Compared with Canva, Adobe Express, Vertex42 and Etsy planner PDFs this is thinner: English month names only (disclosed), no public holidays (disclosed), no event fill, no stickers or covers, and only a first-month HTML sample rather than a full page preview. It does offer five useful kinds (including a teacher roster and lesson grid), Letter/A4, brand colour, Monday or Sunday weeks, and a clear page count. That is enough to keep as a Premium print tool (2/day). AI holiday/event fill would raise demand; it is not required to keep the tool.

C43 close: do not merge this with the travel and moving planners (itinerary, packing list, budget, countdown, relocation, Event Travel Planner). Those plan a trip; this prints a blank paper calendar. It is correctly filed under Design & Marketing. C43’s existing name-collision note (travel-planner vs travel-itinerary-planner) still stands and is not about this page. printable-planner-maker is the odd one in that cluster; leave it as a sibling, not a merge target.

## 22-check table

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Capability | PASS | Kinds, page counts, calendar maths, typo clamping, Download gated at 0. Preview weekday labels are wrong on Monday start (P2). |
| 2 | Completeness | PARTIAL | Solid core for a paper planner; thinner than Canva / Etsy kits (no holidays, English only, limited preview). |
| 3 | Ease of use | PASS | Four clear sections; page count before download. |
| 4 | Layout attractiveness | PARTIAL | Clean form. The monthly sample is a plain HTML table, and it mislabels Monday-start weeks. |
| 5 | Payment process | PARTIAL | Cap dialog quotes $3 / $9.99 and leads to a pass (testers stopped, no card). Print guard quotes $1 (P1, item b). |
| 6 | Information correct | PARTIAL | FAQ and Details are honest. On-page Monday-start sample is wrong. JSON-LD omits $3. |
| 7 | Indexing | PASS | 200, canonical, index. |
| 8 | SEO | PARTIAL | Title, meta, H1, canonical, FAQPage JSON-LD present. hreflang is only en/es; fr/de/pt/hi also 200; /ar 404. Offer missing $3. No VideoObject. |
| 9 | Blog | FAIL | /blog/printable-planner-maker and /blog/printable-planner return 404. |
| 10 | YouTube exists | FAIL | No embed, no VideoObject, catalog n. |
| 11 | FAQ and usage guide | PASS | Start month, Monday weeks, teacher contents, Letter/A4, privacy. Limitations are accurate. |
| 12 | Video shows current capabilities | N/A | No video. |
| 13 | Storage | PARTIAL | sessionStorage `fdp-planner` until the tab closes (matches the privacy line). No project-file Save/Open in the live UI. |
| 14 | Sharing | PARTIAL | “Share this tool” only. The PDF goes through the gated download. |
| 15 | Downloads | PARTIAL | Download PDF correctly blocked at 0, no false downloaded toast. Official files UNVERIFIED-GATED. |
| 16 | Usage count | PARTIAL | Download honors remain 0. Sample grid and page count at 0 are a P2 results fill. Ctrl+P is item (a). |
| 17 | Categorization in section | PASS | Design & Marketing is the right section for a print designer. |
| 18 | Correct site section | PASS | Listed with Brand Kit and other design tools. |
| 19 | AI need and demand | PARTIAL | Manual setup is enough; AI holidays or event fill would close a gap with Canva. |
| 20 | Not full-featured — merge? | PASS (keep separate) | Do not merge with C43 travel/moving planners. |
| 21 | Not useful / no demand | PASS (keep) | Printable planners are in demand. |
| 22 | Duplicates | PASS (no merge) | See C43 close above. |

## Status

DONE
