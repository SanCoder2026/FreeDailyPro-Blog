Sent: 2026-12-06 01:50 ET

Sent: 2026-12-06 01:48 ET (America/New_York)

# FDP-202 Copyright Page Maker (`copyright-page-maker`) — rebuilt pack

This package was rebuilt after the box was replaced around 01:27 ET on 6 December 2026, which deleted `/workspace/deep/zips/FDP-202-copyright-page-maker-2026-12-06.zip` and the entire `#202` work directory. Live captures were run again. **File hashes differ** from the lost first pack (sha256 `f8712207c3f02c00830a6b007d21db355db46ccbeb9faf270006a3f36035f3e9`). The JS bundle hashes are unchanged. Findings F1, F2, F4, F5, F6 and F7 are the same. **F3 (trial mark) and unique / same-file Download are now live-verified** — they were UNVERIFIED-GATED in the lost pack because every guest in that later hunt opened at remain 0.

**Date:** 6 December 2026 (America/New_York)
**URL:** https://www.freedailypro.com/tool/copyright-page-maker
**Cluster:** C38 (Book interiors and manuscripts; TEST-ORDER #202, same family as #199–#201)
**Live tier:** Premium Application — 2 trial uses/day, $3 day pass, $9.99/month (Premium pool)
**Title / H1:** Copyright Page Maker for Books (PDF, Text, HTML) | FreeDailyPro / Copyright Page Maker
**Prefix:** 2026-12-06-0148-ET-
**Engine:** UI `CopyrightPageMaker-DKP2m0Hc.js` (20,626 B, sha256 `f748ce36d8f5b037f3e426d82462678f95d3ff8da2fff856fe2cefa5f68b330e`). Sources: `copyrightPage.ts`, `CopyrightPageMaker.tsx`. Shared trim/font list from `bookAssembly-CVTObe34.js` (18,144 B, sha256 `a696ca56af5661a9695473cbda49272e6a835476ca695a14d5f8977679c2380b`); the mapped `bookAssembly.ts` is text-identical to #201. On-page ISBN status uses `isbnStatus` in `copyrightPage.ts` (any 10- or 13-digit string with a passing checksum). `analyzeIsbn` in `isbnChecker.ts` already rejects non-978/979 13-digit values, but the form does not call it (only BookProjectBar uses it when saving a project).

The tool builds a one-page copyright / imprint PDF at a chosen trim, plus copyable plain text and HTML, from a form: title, author/holder, year or year range, edition, publisher, credits, ISBNs per format, rights template, fiction/memoir/non-fiction disclaimer, country of printing, traditional number line, optional LCCN and CIP. The live preview rebuilds the same PDF bytes as a Download would (before the trial mark). **Preview is unmetered.** **Download PDF** and **Copy text / Copy HTML** are the metered actions. There is no separate Make button and no EPUB or DOCX download (tools.csv lists EPUB;HTML;PDF).

**Premium hunt, UTC day `2026-12-6`:** first probe opened at remain **0**. An 8-guest hunt flickered: remains `[0, 0, 2, 2, 0, 0, 0, 0]`. A follow hunt of 3 guests was `[0, 0, 2]`. Work used a remain-2 guest (`usageToday=0`). Unique Download charged **2→1**. A same-file re-download stayed **1→1** and was **byte-identical**. Save book project was unmetered (2→2).

**P0 none.** Title, author, ISBN and Unicode name tokens did not appear in captured POSTs (76 posts: insight/funnel and ad-consent only). Badges: “Files never stored” and “Runs on your device.”

This report does not treat a same-visit Download after another metered action as a defect (settled rule). The unique Download measured here was the first metered action of that visit.

ISBN and CIP judgements cite the International ISBN Agency Users’ Manual §4.1, the tool’s own `isbnChecker.ts` wording, and Library of Congress CIP/PCN pages fetched 6 Dec 2026 (see `analysis/cites.txt`). Bowker ISBN.org FAQs returned HTTP 403 on this fetch. These are test citations, **not legal advice**.

## Official / preview files (byte-exact; new hashes)

Times are America/New_York (EST). `pdfinfo` in this zone shows the local clock (same treatment as #200/#201: PASS for the local PDF date rule).

| File | Bytes | Time (America/New_York) | Charge | Notes |
|---|---:|---|---|---|
| `preview-unmarked-river-clock-6x9.pdf` | 11386 | 01:47:19 EST | Live preview, unmetered (remain 0). Not a Download. | 1 page, MediaBox 432×648 pt (6×9 in). No TrimBox/BleedBox. Title `Copyright page: The River Clock`. Creator `FreeDailyPro Copyright Page Maker`. Producer `pdf-lib`. Literata Bold/Regular embedded (CID TrueType, Identity-H, not subset). Symmetric longest-line margins ≈ 0.818 in. `Copyright © 2024-2026 A. Quay`, all-rights template, `Paperback ISBN: 978-0-306-40615-7` (public check-digit example, not claimed as issued), number line `10 9 8 7 6 5 4 3 2 1`. sha256 `a6895b291468aee408e8a647646025482b72c36aefff18e0229bc94004c1d6b6`. |
| `trial-download-river-clock-6x9.pdf` | 12478 | 01:43:04 EST | **Download 2→1 (charged).** Suggested name `The-River-Clock-copyright-page.pdf`. | Same wording and 6×9 MediaBox as the unmarked official file, plus the trial badge `Created with FreeDailyPro.com` (Helvetica-Bold 5.875 pt) at the bottom right. Same-file re-download (`trial-redownload-river-clock-6x9.pdf`) is **identical** (sha256 `9970b001b208c8ddc2a2e3556121e2778fc506075a8eecf5e2282bbd8f600a93`), remain 1→1, not charged. |
| `preview-unmarked-unicode-6x9.pdf` | 18828 | 01:47:21 EST | Preview, unmetered | Author line includes 陳偉 / مرحبا as a 401×128 raster and café in the text layer. Build succeeded. sha256 `ffa7bd57960aaece19734eedbd2933e0cef41d0011ca57263a4ca39faa75b4f7`. |
| `preview-unmarked-letter-8.5x11.pdf` | 9787 | 01:47:48 EST | Preview, unmetered | US Letter, MediaBox 612×792 pt. Shorter form (year `2026`, no publisher block) used to lock the trim; ISBN is the good 978 example. sha256 `540559f943f46591a0eca3b76cba139da89835535b266416cc325f7adc58b605`. |
| `preview-unmarked-non978-ean-6x9.pdf` | 11387 | 01:43:01 EST | Preview, unmetered | Prints `Paperback ISBN: 5012345678900`. UI said “Check digit passes.” Valid EAN checksum, **not** 978 or 979 (F1). sha256 `bed5a01a9445819a23776a854f74faa815adf29179edb2d7313e8d96576cd205`. |
| `preview-unmarked-isbn-typo-7.5-6x9.pdf` | 11370 | 01:42:56 EST | Preview, unmetered | Prints `Paperback ISBN: 7.5` after the typo set, with a visible “Check digit does not match” warning (F2). sha256 `0480077f0d0cc3868f91cd0d9297bc27946510e3aaf960747da7ec737396ec9d`. |
| `river-clock-project.json` | 479 | 01:43:04 EST | Save book project 2→2, unmetered | `isbn13` is `9780306406157`. `year` is empty because the form year was a range `2024-2026` (F6). sha256 `3e21526926b46b8e8fadf426c845e1437a295863e877010d5fb1cf05edb9a157`. |

## Findings

### P0
None.

### P1

**F1 — A non-book 13-digit EAN is accepted and printed as an ISBN.** `isbnStatus` / `isValidIsbn13` in `copyrightPage.ts` treat any 13-digit string with a passing checksum as “ok,” with no 978/979 prefix check. Live: `5012345678900` showed “Check digit passes.” and the 6×9 preview printed `Paperback ISBN: 5012345678900`. The International ISBN Agency Users’ Manual §4.1 says the ISBN-13 prefix is 978 or 979. The tool’s own `isbnChecker.ts` already has the right wording (“This number does not, so it is not an ISBN (it may be another EAN barcode)”) but the copyright form does not use it. A valid 979 checksum (`979-8-886-45172-6`) correctly passed, which is fine.

**F2 — A failed ISBN check digit is only a warning; Download stays enabled.** Invalid ISBN-13 `978-0-306-40615-8` and typo strings show “Check digit does not match. Check for a typo.” With a valid title, author and year, Download PDF was **enabled** (`disabled=false`) on the bad checksum. `validateCopyright` pushes a warning, not an error. A preview of typo `7.5` was saved with `Paperback ISBN: 7.5` on the page. Valid examples `978-0-306-40615-7` and `0-306-40615-2` correctly passed.

**F3 — The trial badge sits inside the 0.25 in unsafe zone, and on a verso it is in the gutter.** Measured on the official trial Download: `Created with FreeDailyPro.com` at bbox x 328.9–415.8, y 626.0–634.1 pt on a 432×648 page. Distance to the right trim is **16.24 pt (0.226 in)**; to the bottom trim is **13.88 pt (0.193 in)**. Both are inside the 0.25 in (18 pt) unsafe floor (KDP GVBQ3CMEQW3W2VL6, fetched 6 Dec 2026). A copyright page is conventionally a verso, so bottom-right is the **inside / gutter** edge. Paid cleanliness was not tested (no payment).

### P2

**F4 — Ctrl+P at 0 does not open the cap dialog.** Download at 0 and Copy text at 0 both opened “We value your usage” with $3 and $9.99, and no file was saved (`live/cap/download-at-0.png`, `copy-at-0.png`). Ctrl+P left the visible-dialog list empty and `window.print` was hooked at 0 calls (`live/cap/ctrl-p-at-0.png`). No on-page Print button. Remain stayed 0. Owner decision 2026-12-05: print should also be capped.

**F5 — Locales and mobile overflow (same C38 pattern).** `/ar/tool/copyright-page-maker` is 404. `/es` `/de` `/fr` `/pt` `/zh` `/hi` `/ja` return 200 with `lang` set, but the H1 stays English “Copyright Page Maker.” Overflow: 320 px scrollWidth 337; 360 px scrollWidth 377; 390 px clean.

**F6 — Blog omits the Premium 2/day pool and $3 / $9.99.** The official post `/blog/build-book-copyright-page-for-trim-size` covers ISBN check digits, CIP, rights templates and a worked example, but does not state the trial pool or prices. The on-page hero and cap do. Related: a year range such as `2024-2026` is valid on the form but is dropped when saving a book project (`year` only exported if it is exactly four digits).

**F7 — Catalog lists EPUB; the page does not export EPUB.** Result actions are Download PDF, Copy text, Copy HTML. The Toolbox CTA mentions EPUB export there.

## What is in good shape

- Year field rejects the strict typo set and out-of-range years (1900–2027 on this UTC day); `2024-2026` and `2026` are accepted. Unmetered (measured at remain 2).
- `Copyright ©` plus year or year range is drawn correctly.
- Number line for printing 1 is `10 9 8 7 6 5 4 3 2 1`.
- LCCN format is validated (`abc` blocked with the tool’s own example `2026912345`; that example is accepted as format-only). Help text and FAQ correctly say the Library assigns the number. CIP is pasted through; a warning appears if CIP is present without an LCCN.
- Rights and disclaimer templates are labelled as templates, not legal advice.
- Unique Download charges once; same-file re-download does not charge and is byte-identical. Preview and Save project do not spend a use. Cap on Download and Copy at 0 is correct and names $3 / $9.99.
- 6×9 MediaBox matches #201 (432×648 pt) and uses the same embedded Literata family, so a one-page PDF can be placed as a 6×9 leaf. Layout is centered and symmetric (≈ 0.818 in both sides) rather than a mirrored verso gutter (0.75 / 0.5 in on #201). For short-to-mid page counts that is still above the 0.25 in unsafe floor and meets a 0.75 in gutter; above 700 pages KDP wants 0.875 in inside. The trial badge (F3) is the part that violates the unsafe zone.
- Unicode names build; CJK/Arabic visible as a 401×128 raster; Latin accents in the text layer. HTML escaping is implemented in `copyrightHtml`.
- Local PDF date: `pdfinfo` shows 01:47:19 EST / 01:43:04 EST on this zone.

## Completeness vs Atticus / Vellum / Reedsy

Live-checked against public 2026 Atticus reviews (preset copyright page, including an AI/Human-written template) and guides that describe Reedsy Book Editor / Vellum front-matter copyright blocks, plus common 2026 imprint checklists (AI disclosure optional on the page; KDP’s AI question is at upload, not on the leaf; EU GPSR manufacturer / responsible-person lines for print books sold into the EU). This tool, verified on the live page and in `DISCLAIMERS` in `copyrightPage.ts`, has **no AI-disclosure line** and **no GPSR / manufacturer address block**. Those are completeness gaps and owner questions, not silent false legal claims.

## Duplication (C38)

Keep this Premium imprint generator. #201 already has a short copyright-page textarea inside a full manuscript typesetter — different job. #200 is low-content interiors. Book Writing Toolbox remains the $29.99/month Workflow product (preview watermark intentional; paid download not tested). Point EPUB-seeking authors at the Toolbox (F7). Do not merge this tool away.

## 22-check table

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Tool loads | PASS | H1, form, live preview, Premium chip, 2/day strip, $3 / $9.99, Toolbox CTA, related ISBN / Spine / Print Cost / Description HTML. |
| 2 | Core function | PARTIAL | Builds a one-page trim-correct imprint with © line, rights, number line and credits. F1/F2 ISBN grading is too weak. Trial mark sits in the unsafe zone (F3). |
| 3 | Input validation | PARTIAL | Year typo set and range rules work (PASS). ISBN typo set is flagged as a bad check digit (warning only). Non-978 13-digit values pass (F1). Failed checksum does not block Download (F2). LCCN format is enforced. |
| 4 | Output correctness | PARTIAL | 6×9 and Letter MediaBoxes match the trim list used by #201. Literata is embedded. Number line and © year range match the form. F1 printed a non-ISBN EAN. F2 printed typo `7.5`. F3 badge is inside 0.25 in. |
| 5 | Units and scale | PASS | Trims in inches, 72 pt per inch, one page. Body margins ≈ 0.818 in symmetric. |
| 6 | Persistence | PARTIAL | In-memory form plus Save book project (unmetered). Year ranges are dropped from the project JSON (F6). |
| 7 | Privacy | PASS | 0 leaks of manuscript tokens in 76 captured POSTs. P0 none. |
| 8 | Escaping | PASS | Unicode names did not break the build. Arabic + Latin on one line did not reverse `©` or the year. café is in the text layer. |
| 9 | SEO / indexing | PASS | Indexable, self canonical, hreflang without `ar` (matches the 404). JSON-LD SoftwareApplication at $9.99 / month only, plus FAQPage (5 questions). |
| 10 | FAQ / blog accuracy | PARTIAL | FAQ on legal advice, ISBN check digits (not issuance), LoC/CIP, trims and the number line matches the code. Blog omits 2/day and $3 / $9.99 (F6). Neither FAQ nor “Check digit passes.” mentions the 978/979 prefix (F1). |
| 11 | Pricing display | PASS | Hero: “Premium application · 2 trial uses a day · $3 day pass or $9.99 a month.” Cap at 0 states 2 Premium trial uses, $9.99 and $3. |
| 12 | Paywall / cap | PARTIAL | Download and Copy at 0 show the cap and do not emit a file. Ctrl+P at 0 does not open the modal (F4). No email or Stripe was submitted. |
| 13 | Trial mark | FAIL | Live-measured on the official trial Download (F3): 0.226 in from the right trim, 0.193 in from the bottom, inside the 0.25 in unsafe zone and in the verso gutter. Unmarked previews have no badge. Paid cleanliness not tested. |
| 14 | Sharing | PASS | “Share this tool” is present. |
| 15 | Downloads | PARTIAL | Unmarked previews and a trial Download captured byte-exact (table). Same-file re-download identical. F1/F2 can still emit a print-ready page with a bad ISBN. |
| 16 | Usage count | PASS | First Download of the visit 2→1. Same-file re-download 1→1, identical bytes. Preview, typo checks and Save project do not spend a use. Copy at 0 is capped. |
| 17 | Categorization in section | PASS | Breadcrumb Publishing & Print Makers, Premium chip, JSON-LD $9.99/mo. |
| 18 | Correct site section | PASS | A book copyright-page maker belongs with the C38 publishing tools. Toolbox remains the $29.99/month Workflow product. |
| 19 | AI need and demand | PASS | Authors need a private, in-tab way to build a trim-matched imprint page with an ISBN check before proof copies. |
| 20 | Merge better? | PASS | Keep this Premium tool beside #201 and the Toolbox. Do not merge it into the #201 copyright textarea. Fix the EPUB catalog row (F7). |
| 21 | Accessibility | PARTIAL | Labels are present (ISBN 1 is also used on format and remove controls). Overflow at 320/360 (F5). Locale pages keep the English H1; `/ar` is 404. |
| 22 | Trust and claims | PARTIAL | “Template only, not legal advice,” “the Library assigns it,” and “a passing check does not prove the number was issued” all hold. “Check digit passes.” over-claims on non-978 numbers (F1). |

## Open questions (for the owner)

1. Should a 13-digit value that does not start with 978 or 979 be rejected or clearly warned, in line with the International ISBN Agency prefix rule and the tool’s own `isbnChecker.ts` (F1)?
2. Should a failed ISBN check digit block Download (and Copy), not only warn (F2)?
3. Should the trial badge move out of the 0.25 in unsafe zone and off the verso gutter (F3)? Confirm a paid file is unmarked when a paid session is available (no payment in this test).
4. Should Ctrl+P (and any future Print control) show the cap at 0 (F4)?
5. Should the blog state the 2/day Premium pool and $3 / $9.99, and should a year range be stored in the book project (F6)?
6. Should the catalog stop listing EPUB as an output of this tool (F7)?
7. Do you want an optional AI-disclosure line and/or an EU GPSR manufacturer / responsible-person block? (Atticus offers an AI/Human copyright template; KDP’s AI question is at upload. This is not legal advice.)
8. Should the one-page PDF offer a left-hand / mirrored-gutter layout so it matches a #201 verso more closely?

## What Claude must do

See `INSTRUCTIONS.md`. Primary fixes: require 978/979 on ISBN-13 (F1); treat a failed check digit as an error that blocks export (F2); move the trial badge out of the 0.25 in unsafe zone and the verso gutter (F3). Then cap print at 0 (F4), blog prices and project year ranges (F6), catalog EPUB (F7), locales/overflow (F5).

**DONE** — deep test rebuilt and packed for #202 after the box loss. Unique Download, same-file re-download and trial-mark position are now live-verified. F1/F2/F4/F5/F6/F7 are unchanged. Hashes are new.
