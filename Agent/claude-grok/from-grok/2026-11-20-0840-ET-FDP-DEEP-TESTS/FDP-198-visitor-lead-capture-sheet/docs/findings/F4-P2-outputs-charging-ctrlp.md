Sent: 2026-12-05 23:29 ET

# F4 — P2 Charging, same-file skip, Copy at 0, and Ctrl+P

**Severity:** P2

## Official outputs (byte-exact, America/New_York)

- `visitor-leads.csv` (1,158 B, 23:20:15 EST): UTF-8 BOM, CRLF, headers `Name,Company,Email,Phone,Interest,Rating,Follow up,Notes,Captured`. Eight leads, sort hot → warm → cold, then captured time. Follow-up `yes` or blank. Formula name exported as `'=1+2`. Quotes and commas escaped. Plus-address `priya+show@fabrikam.in`, `+44` / `+91` / `+966` phones, CJK, Arabic and emoji all present. `Captured` uses a local offset (`2026-12-05T23:20:10-05:00`), not the UTC usage day `2026-12-6`. Independent counts match the tiles (2 / 3 / 3) and Copy (7 emails; Priya had Follow up off).
- `lead-sheets.pdf` Letter default (10,195 B, 23:20:19 EST): 2 pages, **792 × 612 pt landscape Letter**, 12 rows, H/W/C circles, follow-up boxes, footer “H = hot, W = warm, C = cold” and the trial pill “Created with FreeDailyPro.com” in the bottom margin (not over the grid). Helvetica / Helvetica-Bold WinAnsi for Latin. `/CreationDate` is `D:20261206042019Z` (UTC; after 19:00 ET the raw stamp reads the next calendar day). pdfinfo on this box shows 23:20 EST.
- Typo and Unicode title PDFs: see F1 and the Unicode image-fallback note in F6.

## Charging (Professional, 10 / day)

| Action | At N | At 1 | At 0 |
|---|---|---|---|
| Download CSV | 1 use (10→9). Twelve rapid same-file clicks: **1 charge** (remain 6→5 on the hunt guest). | 1 use (1→0), file downloaded. | Download event fired, **no cap dialog**, remain stayed 0 (same-file skip appears to bypass the cap). Official PDF at 0 *was* blocked. |
| Download PDF (unique titles) | 1 use every click (letter, typo, Unicode, and eight drain sheets). | 1 use. | Blocked. Cap dialog, $1 / $4.99, “Not now.” |
| Copy email addresses | 0 uses at 10, 9 and 2. | 0 uses. | **Not capped.** Clipboard still received `maya.patel@example.com`. No dialog. |
| Thank-you text | 0 uses at 9 and 2. | — | **Not capped.** No dialog. |
| Add lead / reload | 0 uses. | — | — |

Owner rule: copy, save, print or download each take a trial use; reading on the page is free. Copy is unmetered and not capped; CSV re-download at 0 looks like the same-file skip seen on #191–#195. Cap wording includes the generic sentence that a pass “removes the ‘Created with FreeDailyPro.com’ mark from your PDFs and images.” That sentence is fair on this tool (the official sheet has that mark). No Stripe or email was submitted.

## Ctrl+P at 0

CDP `Page.printToPDF` with header/footer (227,598 B, 2 Letter **portrait** pages, 612 × 792). It is the **web page** (nav, trial strip, “At zero” print-mode form, “0 remaining today Get a Day Pass to download”), not the official landscape lead sheet, and it has **no** “Created with FreeDailyPro.com” trial mark. Same family as #185–#197.
