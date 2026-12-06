Sent: 2026-12-06 02:22 ET

Sent: 2026-12-06 02:20 ET (America/New_York)

# FDP-FIX-RETEST-198-BADGE — #198 consent + #200/#201 trial-badge placement

Focused retest package (not a full 22-check of a new tool). Claude claimed #198 consent was on main as commit `0e25b781`. That claim is not verification. This pack checks the live site. #204 manuscript-formatter is not in this zip.

**Date:** 6 December 2026 (America/New_York)
**Prefix:** 2026-12-06-0220-ET-
**UTC usage day:** `2026-12-6`
**Guests only.** No Admin, no payment, no API/MCP, no ad clicks.

## Verdicts

| Item | Verdict |
|---|---|
| #198 visitor-lead-capture-sheet consent (required checkbox, Consent CSV column, cap at 0, no lead POSTs, mobile, reload) | **verified-fixed** |
| #200 low-content-interior-maker trial-badge placement (official trial Download, 6×9 / 8.5×11 / 8.5×8.5) | **FAIL on 6×9 vs the 0.25 in outside/top/bottom floor; FAIL on every verso vs the 0.375 in inside/gutter floor for 24-page files.** Same geometry as #202 F3 on 6×9. |
| #201 book-interior-maker trial-badge, unique Download, same-file re-download (closes the #201 F3 UNVERIFIED-GATED row and unique/re-download rows) | **UNVERIFIED-GATED** — 16 Premium guests, all remain 0 / usageToday 2. No official trial PDF. |

KDP cite (fetched 6 Dec 2026): https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6 — outside/top/bottom at least 0.25 in (6.4 mm) without bleed; inside (gutter) 0.375 in (9.6 mm) for 24–150 pages. See `cites/kdp-GVBQ3CMEQW3W2VL6.txt`.

---

## 1) #198 Visitor Lead Capture Sheet — consent

**URL:** https://www.freedailypro.com/tool/visitor-lead-capture-sheet
**Live tier:** Professional Tools — 10 trial uses/day (cap dialog: “shared by all Professional Tools”), $1 Day Pass / $4.99 monthly.
**Owner decision #5 (5 Dec 2026):** add a consent checkbox for collected leads.
**Owner decision #6:** when trial uses run out, block CSV download with the cap dialog.

### Deployed JS vs the 5 Dec 2026 pack (the fix is live)

| File | 5 Dec 2026 pack | Live 6 Dec 2026 02:15 ET | Change |
|---|---|---|---|
| UI | `VisitorLeadCaptureSheet-e8cSkm9z.js` 14,022 B, sha256 `9b96df281af445599087d31899aefab2d42fec75514e24cfdf14710de1d72108` | `VisitorLeadCaptureSheet-Dkxm5DrK.js` 14,389 B, sha256 `8a3fb3eaff20ae738120abef9ecf1537646209d0bb121f85230ee1457194097f` | **new chunk** |
| lead ops | `leadOps-D1HdMDUH.js` 2,590 B, sha256 `0ee60b086082cbd663864373e88725f9fe91c9cab6928131e338cc0832656321` | `leadOps-CerqOUJO.js` 2,653 B, sha256 `3a60e88423c1023dbe4b6236652b5a3c340753a62745216a9ae8c6bf200e82f1` | **new chunk** (adds Consent) |
| CSV helper | `csvParse-eP1CzDn2.js` 1,661 B, sha256 `f5e90a378be3f3a87927e14fcacd57ecebc23e99f3901da581176c3e970fc70e` | same name, same sha256 | unchanged (writer already prefixes formula-like cells with `'`) |

Git commit `0e25b781` was not checked in this guest-only pack. The live hashes are the verification.

### Checklist (all hold → verified-fixed)

| Check | Result |
|---|---|
| Add lead blocked without consent | **PASS.** `[data-testid="lc-add"]` stays enabled, but click is a no-op: list total 0→0. Toast: “Tick the box to confirm the visitor agreed to share their details.” Evidence: `evidence/add-without-consent.png`. |
| Consent text | **PASS against decision #5** (checkbox is present and required). Live label, verbatim: **“I agree to share my details with the event host”** (`data-testid="lc-consent"`). Note: the exhibitor fills the form, so the first-person wording reads as if the visitor is ticking the box. It is not a GDPR/legal-claim sentence. See the short owner question in PRIORITIES. |
| Consent column in the official CSV | **PASS.** Header is `Name,Company,Email,Phone,Interest,Rating,Follow up,Notes,Captured,Consent`. Values are **`yes` or empty**, not true/false and not a timestamp. The timestamp lives in **Captured** (`2026-12-06T02:19:08-05:00`, visitor-local ET). A sessionStorage-seeded lead with no `consent` field exported Consent empty. Consented adds exported `yes`. File: `evidence/visitor-leads.csv` (528 B, UTF-8 BOM, sha256 `bf5fb26043200a1f28a4cb08dc6dad6285e6861a54362961ff39966498fb115f`). |
| CSV-injection escaping | **PASS.** Shared writer `T()` in `csvParse-eP1CzDn2.js` prefixes cells matching `/^[=+\-@\t\r]/` with a single quote. Live row: `'=1+2,'=cmd,inject@example.com,4155550102,'+SUM(1),warm,yes,'@cmd,2026-12-06T02:19:08-05:00,yes`. |
| Consent survives reload | **PASS.** Six leads in `sessionStorage` key `fdp-visitor-leads-v1` survived reload (total 6→6, 1,307 B). Follow-up storage also kept `consent: true` on ticked leads. |
| Consent survives import | **N/A.** No CSV file input and no Import control on the live page (only Download CSV). The parser would accept `consent === true` from JSON in sessionStorage, but there is no import UI to test. |
| Mobile 320 / 360 / 390 | **PASS.** Consent checkbox and “Add lead” stay in view. Overflowing control count = 0. Requested viewports 320/360/390; measured `innerWidth` 329/377/390 (Chromium mobile chrome), `scrollWidth` equals `innerWidth`. Screenshots: `evidence/198-mobile-320.png` (and 360, 390). |
| CSV cap at 0 | **PASS.** Remain-0 guest: Download CSV produced **no file**, cap dialog “WE VALUE YOUR USAGE / Today's trial uses are done”, remain 0→0. Decision #6 still holds. Evidence: `evidence/198-csv-at-0.png`. |
| No lead data in POSTs | **PASS.** 173 POSTs (funnel.hit, insight.hit, Google analytics / fundingchoices / pagead). Token scan of names, emails, phones, Unicode, and injection strings: **0 leaks.** `live/198/privacy/posts.json`. |

Official unique CSV charged **10→9**. Same-file re-download **9→9**, uncharged, **byte-identical** (`evidence/visitor-leads-redownload.csv`).

---

## 2) Trial-badge placement — #200 official, #201 gated

Badge text on the official #200 PDFs: `Created with FreeDailyPro.com`, Helvetica-Bold, bottom-right, same on every page (recto and verso share one bbox). Origin is PDF top-left (PyMuPDF). Bottom distance = pageHeight − y1. Odd pages = recto (gutter = left, outside = right). Even pages = verso (gutter = right, outside = left). Interiors are 24 pages, no bleed, so the KDP floors are 0.25 in outside/top/bottom and **0.375 in inside**.

### #200 live engine (changed since the 6 Dec pack)

| | 6 Dec #200 pack | Live this retest |
|---|---|---|
| UI chunk | `LowContentInteriorMaker-B-klvDMm.js` 10,390 B, sha256 `0e9ff48b768c2ad2c7a05c8c3bc55138a82d89bbaa3207eddcb0c200a137c26a` | `LowContentInteriorMaker-lC7VtL4A.js` 10,390 B, sha256 `867d8513b989face3650b55559d46de7b45d47ed36f5d9bc5d7e539d130fcf52` (same length, **not** byte-identical) |
| Observed tier | Premium, 2/day, in the 6 Dec pack | **Professional, limit 10**, `tier: "professional"`, scope **without** `:premium`. Hunt remains: `[0,0,0,0,0,0,0,0,0,0,0,0,10,0,10,0,0,0,10]` (19 guests; three opened at remain 10). |

The 6×9 trial-badge bbox is **unchanged** from the 6 Dec official 6×9 measure: `[328.91, 626.03, 415.76, 634.12]` pt.

### Official #200 trial Downloads (lined interiors, 24 pages, 0.5 in form margin)

Each trim used a fresh remain-10 Professional guest. Make interior charged **10→9**. Download PDF was the first Download of that visit. Same-file re-download was uncharged and byte-identical on all three trims.

| Trim | Official file | Bytes | sha256 | Unique remain | Re-download remain | Font pt | Left / Right / Top / Bottom (in) | vs 0.25 outside/top/bottom | vs 0.375 gutter (24 pp) |
|---|---|---:|---|---|---|---:|---|---|---|
| 6×9 | `lined-6x9-24p.pdf` | 24,953 | `3295e4c72519da3f8a91d1817b31193320b55193934fc0785f16afaa4b7a02d3` | 9→0 (usageToday 1→10; see note) | 0→0, identical | 5.875 | 4.5682 / **0.2256** / 8.6948 / **0.1928** | **FAIL** (right and bottom) | Recto gutter 4.5682 clear; **verso gutter 0.2256 FAIL**, and also under 0.25 |
| 8.5×11 | `lined-8.5x11-24p.pdf` | 22,640 | `02a04343d2c1ee4c93fc7de5f1cd61dd5c9e8e8805432f17eac3507ee1d9606a` | 9→9, uncharged | 9→9, identical | 8.000 | 6.5503 / 0.3072 / 10.5844 / 0.2626 | PASS (clears 0.25) | Recto gutter 6.5503 clear; **verso gutter 0.3072 FAIL** (under 0.375) |
| 8.5×8.5 | `lined-8.5x8.5-24p.pdf` | 22,391 | `3a4cdde33972d493db51aea20643a09cf3ae2d8ae10ca2a324feb2c893682bf4` | 9→9, uncharged | 9→9, identical | 8.000 | 6.5503 / 0.3072 / 8.0844 / 0.2626 | PASS (clears 0.25) | Recto gutter 6.5503 clear; **verso gutter 0.3072 FAIL** (under 0.375) |

The mark sits at the **same bottom-right corner on recto and verso**. On verso that corner is the **gutter**. Font size and inset scale with trim width (5.875 pt / 0.226 in right on 6×9; 8 pt / 0.307 in right on the 8.5 in trims), which is why only 6×9 misses the 0.25 in outside/bottom floor.

Crops: `evidence/lined-6x9-24p-recto-badge-crop.png`, `…-verso-badge-crop.png`, and the matching 8.5×11 / 8.5×8.5 files. Full measure: `analysis/badge-measure.json` (every page); short table: `analysis/badge-measure-summary.json`.

**Remain note (not a new charging finding, recorded because the brief asked for remain values):** 8.5×11 and 8.5×8.5 unique Downloads after Make in the same visit stayed 9→9 (settled per-visit rule). The 6×9 unique Download on scope `dev:54862955-9c27-4b85-9f2c-dd30ae17bc9a` jumped usageToday **1→10** and remain **9→0**. Many other Professional guests on this tool also **opened already at usageToday 10 / remain 0**. Treat the 6×9 jump as the same pool flicker unless a later isolated retest shows it is the Download click itself.

### #201 UNVERIFIED-GATED

**URL:** https://www.freedailypro.com/tool/book-interior-maker
**Live tier:** Premium Application — 2 trial uses/day (`tier: "premium"`, scope suffix `:premium`).
**Hunt:** 16 fresh guests (`201e0`–`201e15`), every one remain **0**, usageToday **2**. No leftover remain≥1 guest from the #200 hunt (those were Professional scopes). No official trial PDF, so the #201 F3 row and the unique / same-file re-download rows stay **UNVERIFIED-GATED**.

Live engine is **not** the 6 Dec pack chunk: `BookInteriorMaker-B_lCqp-2.js` 19,655 B, sha256 `461c2d59c1f69f0e06abfa292ca556bf8f7a8d137f6f6447691ee2c72e852b06` (was `BookInteriorMaker-C6CJckY_.js` sha256 `86e3054ca6fb73a792aa92f0baf205b9ac8615cafa18af9f8c3bc1b8b84d9e25`). Because the chunk changed and no trial PDF was captured, do not assume the #200/#202 numbers apply to #201 without a later Download.

---

## What this pack is not

This is not a full 22-check of #198, #200, or #201. Charging is recorded only where the brief asked for remain values. Suggested marketing copy is not in this pack.
