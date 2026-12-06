Sent: 2026-12-05 23:29 ET

# FDP-198 Visitor Lead Capture Sheet (`visitor-lead-capture-sheet`)

**Date:** 5 December 2026 (America/New_York)
**URL:** https://www.freedailypro.com/tool/visitor-lead-capture-sheet
**Cluster:** C02 (Trade Show & Booth; mapped in DUPLICATES.md to Event Booth Manager #183)
**Live tier:** Professional Tool — 10 trial uses/day, $1 day pass, $4.99/month (Professional pool)
**Title / H1:** Visitor Lead Capture Sheet - Booth Leads, Phone or Paper / Visitor Lead Capture Sheet
**Prefix:** 2026-12-05-2317-ET-

This is a Professional booth lead list and a blank paper-sheet printer, not a CRM, a badge scanner or an Event project editor (those limits are live-verified on the page). In Capture, the exhibitor types name, company, phone, email, interest and notes, rates the visitor hot / warm / cold, and flags follow-up (on by default). Tiles show total and the three ratings. Duplicates matching the same email (lowercased) or the same digits in the phone (six or more) offer Add anyway or Cancel. Outputs are Download CSV, Copy email addresses (follow-up leads only, hottest first), and a per-lead Thank-you text that fills `{name}` (first word), `{interest}` and `{company}`. In Print sheets, the exhibitor picks columns, rows per page, pages, US Letter or A4, and an accent colour, and downloads a landscape PDF of blank rows with H/W/C circles. There is no Try a sample, no Save / Open project, and no CSV import on this URL.

The page engine is `VisitorLeadCaptureSheet-e8cSkm9z.js` (14,022 B, sha256 `9b96df281af445599087d31899aefab2d42fec75514e24cfdf14710de1d72108`). List logic is `leadOps-D1HdMDUH.js` (2,590 B, sha256 `0ee60b086082cbd663864373e88725f9fe91c9cab6928131e338cc0832656321`, **byte-identical** to #183). CSV uses `csvParse-eP1CzDn2.js`. Sheet PDFs use `pdfText-QCI7MBKX.js` (new hash vs #177 / #183: Latin is still Helvetica WinAnsi; CJK / Arabic / emoji in the title are drawn as an image). Copy goes through `useShareGate-Cj0eBQbi.js`; downloads through `useExportGate-B4wryRvs.js`.

Leads are kept in `sessionStorage` key `fdp-visitor-leads-v1`. They survive a same-tab reload and are gone when the tab is closed or when a second tab is opened. Nothing in the captured `usage.log` / `usage.check` bodies carried a visitor name, email or phone. “Files never stored / Runs on your device” and the FAQ line “Only in this browser tab. Nothing is uploaded or stored on our side” matched this run. P0 none.

**#197 freeze:** Playwright sessions on this tool did not freeze (evaluate at 0.5 s, 2 s and 8 s). The earlier name-badge-maker freeze also did not recur in a fresh Chromium with `serviceWorkers: 'block'`. R1 (Unicode badge PDF) and R2 (Make badges charging) were run once (10→9) and saved as a v2 note under the #197 work folder; the sent #197 zip was not edited.

## Official files (byte-exact)

| File | Bytes | Time (America/New_York) | Charge | Notes |
|---|---:|---|---|---|
| `visitor-leads.csv` | 1158 | 23:20:15 EST | remain 10→9, `usageToday` 0→1 | UTF-8 BOM, CRLF. Eight leads (Maya Patel, فاطمة أحمد, 陳偉, James O'Brien, `'=1+2`, Priya Sharma, Alex 🎉, script name). Independent rating / follow-up counts match the tiles and Copy. sha256 `9fbb8cfac3ac4f27e08a7bd018b054991c2385064f6faac092ec8f2809b28196` |
| `lead-sheets.pdf` (default Letter) | 10195 | 23:20:19 EST | remain 9→8 | 2 landscape Letter pages (792×612 pt), 12 rows, trial pill in the margin. Toast “2 sheets downloaded”. sha256 `9655a0b32e9cf9eff461b16cdeb8fb981f39b8cf186c1d2378020adb1aa92025` |
| `lead-sheets.pdf` typo (`4.200` / `7.5`) | 13514 | 23:20:20 EST | remain 8→7 | 4 pages, 7 rows, silent typo (F1). sha256 `1db4490f5d12454c50ab4707dd90b933147253309f43c50459e6fd90d2cf5552` |
| `lead-sheets.pdf` Unicode A4 title | 156615 | 23:20:21 EST | remain 7→6 | 1 landscape A4 page (841.89×595.28 pt). Title “陳偉 / فاطمة / 🎉 leads” is visible as a raster image; “leads” and the subtitle stay as text. sha256 `3914bc36d013375297d7f1b8c9b0aca4f68b7397971d93470adde00b0dd993a4` |

Copy email addresses at remain 9 used **0 uses** and copied seven follow-up addresses, hottest first (Priya excluded). Thank-you text of the first list row used **0 uses**. Sample is absent, so it could not change remain. Twelve rapid same-file CSV clicks charged once (remain 6→5). `usage.log` / `usage.check` bodies carried `toolId` and a device scope only.

## Findings

- **P0:** none. Visitor emails and phones did not leave the device in this capture.
- **P1:** none live-verified. Official CSV rows, tiles and Copy agreed. Unicode names and formula escaping held in the CSV. Printed sheets are blank by design; the Unicode title rendered.
- **P2:** typo pages/rows (F1); no Event project / sample / import on this URL (F2); official blog calls this a Premium Application with 2 trial uses/day (F3); Copy / Thank-you unmetered and not capped at 0, CSV same-file skip at 0, Ctrl+P unmarked page chrome, UTC PDF date (F4).
- **P3:** hero “Ads-free unlimited usage” and missing Professional chip; overflow 9 / 17 px; `/ar` 404; English H1 on locale pages; YouTube channel only (F5).

## 22-check table

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Tool loads | PASS | H1, Capture / Print modes, add form, FAQ. First probe (23:17 EST) opened at 10 remaining, UTC day `2026-12-6`, `usageToday` 0, no freeze. Later contexts often also opened at 10 with a new device scope (pool flicker). |
| 2 | Core function | PASS | Add, rate, follow-up, dedupe with Add anyway, CSV, Copy emails, Thank-you fill-in, blank landscape PDF. No sample, project file, import, badge scan or consent column — see F2. |
| 3 | Input validation | PARTIAL | Empty row, bad email, 1-letter TLD, display-name email and short phones are blocked with a clear toast. Plus-addressing, trimmed spaces, 6-digit phones, `+44` / `+91` / extensions pass. Pages/rows typo values are silent (F1). |
| 4 | Output correctness | PASS | Official CSV matches tiles and Copy; sort is hot → warm → cold then captured time; local `Captured` timestamps; formula prefix; Unicode preserved. Official PDF is the stated landscape Letter, 12×2. Unicode title is visible (image fallback). |
| 5 | Units and scale | PASS | Letter 11×8.5 in landscape and A4 297×210 mm landscape measured from the media box. Rows and pages match the defaults and the typo file (12 / 2 and 7 / 4). |
| 6 | Persistence | PARTIAL | Same-tab reload kept 8 leads. A new tab did not share the list. Closing the tab wipes it, as the empty-state copy says. No Event project file to save (F2). |
| 7 | Privacy | PASS | No visitor PII in captured POSTs. sessionStorage only, disclosed. “Files never stored / Runs on your device” matched this run. P0 none. |
| 8 | Escaping | PASS | `<script>alert(1)</script>` in a name was shown as text, not run. Thank-you copy is plain text. CSV prefixes `'` on `=1+2` and quotes `&` / `"` correctly. CJK, Arabic and emoji round-trip in the CSV; sheet titles use an image fallback. |
| 9 | SEO / indexing | PASS | Indexable (no robots noindex), canonical, FAQPage / SoftwareApplication / Breadcrumb JSON-LD (offer $4.99/mo), 11 hreflang links. Official guide 200 and linked. Unofficial lead blogs 404. |
| 10 | FAQ / blog accuracy | PARTIAL | On-page FAQ matches storage, duplicates, landscape sheets and the CAN-SPAM disclaimer. The official guide mislabels the tool as Premium with 2 uses/day and omits $1 / $4.99 in that sentence (F3). |
| 11 | Pricing display | PARTIAL | Trial 10, $1 and $4.99 are correct on the hero and in the cap dialog. Hero uses “Ads-free unlimited usage” and has no Professional chip (F5). JSON-LD lists $4.99/mo only. The official guide is wrong on tier and trial size (F3). |
| 12 | Paywall / cap | PARTIAL | Download PDF is capped at 0 with the right prices. Download CSV at 0 fired a download and skipped the dialog. Copy and Thank-you were not capped (F4). No Stripe or email was submitted. |
| 13 | Trial mark | PASS | Official PDFs carry “Created with FreeDailyPro.com” in the bottom-right margin, not over the grid. Ctrl+P at 0 has no official trial mark (F4). The cap sentence about removing a PDF/image mark applies to this tool’s PDF. |
| 14 | Sharing | PASS | “Share this tool” is present. Copy emails and Thank-you write text to the clipboard; nothing is hosted. |
| 15 | Downloads | PASS | Official CSV and three official PDFs captured byte-exact and independently checked (counts, page size, row counts, Unicode image, formula escape). |
| 16 | Usage count | PARTIAL | CSV 1 use; unique PDFs 1 use each; rapid same-file CSV 12 clicks / 1 charge; Copy and Thank-you 0 at N, 1 and 0 (F4). Adding a lead is not metered. |
| 17 | Categorization in section | PASS | Live breadcrumb Trade Show & Booth, cap “shared by all Professional Tools,” JSON-LD $4.99/mo and TEST-ORDER (C02, Professional) agree. The official blog’s Premium / 2-uses line does not (F3). |
| 18 | Correct site section | PASS | Trade-show booth lead capture belongs here. Event Booth Manager remains the Premium pack (F7). |
| 19 | AI need and demand | PASS | A phone list plus a paper backup is a real stand job. The page does not claim to be a CRM, a consent register or a legal compliance tool. |
| 20 | Merge better? | PASS | Keep the standalone Professional sheet. Cross-link #183; do not fold it only into the Premium pack (F7). |
| 21 | Accessibility | PARTIAL | Labels and test ids (`lc-name`, `lc-add`, `lc-csv`, `lp-make`…). Overflow at 320 / 360 (F5). Locale pages are English-only. Print mode is usable at 390. |
| 22 | Trust and claims | PARTIAL | Storage, duplicate warning, landscape PDF, CSV order and “nothing uploaded” match reality. The Event Suite join-up line, the blog’s Premium / 2-uses sentence, unmetered Copy at 0, and the UTC PDF date do not (F2–F4). |

## Suggested visible copy

- Hero pass chips: drop “Ads-free unlimited usage.” Show “Professional Tool” and the $1 day pass / $4.99 monthly prices only.
- Official blog: replace “Premium Applications, which get 2 trial uses a day” with “Visitor Lead Capture Sheet is a Professional Tool with 10 trial uses a day. A $1 day pass or a $4.99 monthly pass applies after that. Event Booth Manager is a Premium Application with its own trial.”
- If Copy stays unmetered, say so next to the button; if it should meter, cap it at 0 like Download PDF.

## Engine and hashes

| Module | Bytes | sha256 |
|---|---:|---|
| `VisitorLeadCaptureSheet-e8cSkm9z.js` | 14022 | `9b96df281af445599087d31899aefab2d42fec75514e24cfdf14710de1d72108` |
| `leadOps-D1HdMDUH.js` | 2590 | `0ee60b086082cbd663864373e88725f9fe91c9cab6928131e338cc0832656321` |
| `pdfText-QCI7MBKX.js` | 1548 | `544249d5563f9e505ed1fcbb943f417facf01a90c0b8ce9a6b06b4c0631c062c` |
| `csvParse-eP1CzDn2.js` | 1661 | `f5e90a378be3f3a87927e14fcacd57ecebc23e99f3901da581176c3e970fc70e` |
| `useShareGate-Cj0eBQbi.js` | 563 | `bec5657f017f6ee403abe54b0877bd1148e3128ed77912f2765b4e0f8a3a0167` |
| `useExportGate-B4wryRvs.js` | 415 | `694727541bd467b8350f3203ada841655f79a9a8104f54c531514b93991d3aa8` |
