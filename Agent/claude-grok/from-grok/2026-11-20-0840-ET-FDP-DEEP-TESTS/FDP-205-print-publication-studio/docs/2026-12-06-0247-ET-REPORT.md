Sent: 2026-12-06 02:48 ET

Sent: 2026-12-06 02:47 ET (America/New_York)

# FDP-205 Print & Publication Studio — `print-publication-studio`

**Date:** 6 December 2026 (America/New_York)
**Live URL:** https://www.freedailypro.com/tool/print-publication-studio
**Tier:** Workflow Product (own plan). Not covered by Professional or Premium day/monthly passes.
**Live price:** $29.99 / month with a 7-day trial the first time. CTA: “Start 7-day trial · $29.99/mo”. JSON-LD Offer is also `29.99` USD / month.
**$49.99:** not this product. Live catalog uses `fo = 29.99` for Print & Publication Studio. `$49.99` is Event Suite Premium only (`index-Bf7xe7Zj.js`, fetched 6 Dec 2026).
**Engine:** `PrintPublicationStudio-CRe1k5sd.js` 19,495 B, sha256 `a1384c7a92ae363b69c72bb87725d4c25f6b0554673edaf854a3e27eab340b51`
**Gate:** `WorkflowProductGate-t0n9CMf_.js` 4,438 B, sha256 `f50fff77342803909bc5b26a3d174f8be2192334321327c1867a2e2ef9c69328`
**Guest test:** Playwright Chromium + Firefox, `serviceWorkers: 'block'`, `timezoneId: America/New_York`. Subscribe stopped at `/profile` sign-in. No email sent, no card, no Admin, no ads clicked.
**Official desk outputs:** UNVERIFIED-GATED. A guest never reaches the desk (`#pp-name`, Save, Add PDF parts, Make print and web PDFs). Code-replay PDFs in `official/code-replay/` are labeled as such and are not official UI downloads.

## Intent

Confirm what this Workflow actually is (live page and JS first), whether it reuses #200–#204, whether those findings carry in, how a guest is gated, whether $29.99 or $49.99 appears on the paywall, how projects are stored, and whether the product justifies its price against Atticus, Vellum, Reedsy, and sibling FreeDailyPro tools.

## What it actually is (live + code)

It is **not** a bundle of Low-Content Interior Maker, Book Interior Maker, Copyright Page Maker, EPUB Maker, or Manuscript Formatter.

It is a **catalog / magazine series desk**: a local publication project (name, series, cadence, page size, trim margin, crop marks, web numbers, brand), an edition ledger (issue, title, date, status, notes, part file names), and one export that packs already-made PDF parts into:

- a **print PDF** (each source page plus the chosen trim margin, optional crop marks)
- a **web PDF** (concatenated pages, optional bottom-center numbers, then a “balanced” compress if smaller)
- a **contents sheet**
- a ZIP with those three files plus a manifest with checksums
- Ledger CSV and a publication log CSV

The copy, FAQ, blog, and on-desk links all say you bring PDFs from Catalog Maker, Magazine Maker, Document Assembler, or your own design tool. The Studio does not draw the pages, does not check CMYK or printer bleed profiles, and does not replace those apps.

Page sizes in code: US Letter, A4, A5, Tabloid only. Trim margin 0–25 mm (default 3). Crop marks require 2 mm or more (`Ke()` returns `[]` below that). Cadence: none / monthly / quarterly / yearly (used to prefill the next issue date).

## Reuse vs #200–#204 (JS hashes)

Live HTML for this tool does **not** load the #200–#204 engines. Hashes below were taken from each tool’s live page on 6 Dec 2026 and compared with the #205 asset list.

| Tool | Live engine | Bytes | sha256 | Loaded by #205? |
|---|---|---:|---|---|
| #205 Print & Publication Studio | `PrintPublicationStudio-CRe1k5sd.js` | 19495 | `a1384c7a92ae363b69c72bb87725d4c25f6b0554673edaf854a3e27eab340b51` | yes |
| #200 Low-Content Interior Maker | `LowContentInteriorMaker-lC7VtL4A.js` | 10390 | `867d8513b989face3650b55559d46de7b45d47ed36f5d9bc5d7e539d130fcf52` | no |
| #201 Book Interior Maker | `BookInteriorMaker-B_lCqp-2.js` | 19655 | `461c2d59c1f69f0e06abfa292ca556bf8f7a8d137f6f6447691ee2c72e852b06` | no |
| #202 Copyright Page Maker | `CopyrightPageMaker-DKP2m0Hc.js` | 20626 | `f748ce36d8f5b037f3e426d82462678f95d3ff8da2fff856fe2cefa5f68b330e` | no |
| #203 EPUB Maker | `EpubMaker-qHDf-tNZ.js` | 32892 | `571085736260f30d7c53cc64e8952bddd1e1661385099ac3bb959935e94c0814` | no |
| #204 Manuscript Formatter | `ManuscriptFormatter-CNQgXFaa.js` | 20874 | `37988f14f250f074cce776f08811755a525519e0061b8f328f6869004db46be5` | no |
| Catalog Maker | `CatalogMaker-D7o4aTX4.js` | 31916 | `71dd2a6489dd07036eb0eb0ee094ec47ca712137067461cc58eac0780598bdd6` | no |
| Magazine Maker | `MagazineMaker-BJ8pj93-.js` | 33986 | `54086db60cabb539ebd0cb46cc09459a5cad3f28389c4e0547e988accd9a0c5f` | no |
| Document Assembler | `DocumentAssembler-sP9Z2yoo.js` | 9766 | `fe66cf55d70366e80f07ed1d7eaa16b829bd9a50f0b11cce468db64870d06909` | no |
| Add Page Numbers | `AddPageNumbers-CiMNL2k7.js` | 9276 | `20f61d53115cfe027d8cc1ccba20f7ef56ba4432a0c856b13b624839fc1433ce` | no |

Shared chunks that **are** used:

- `operations-BUKK7DKD.js` (70,812 B, sha256 `f7b7371ca3ad25160eb2f29e024948e04f143cac6bbe9e7b55d9767541543b41`) for web-PDF page numbers and compression — same document-ops helper, not the Add Page Numbers UI.
- `simplePdf-D-M2HzXE.js` for the contents sheet (letter or A4 only).
- `auditLog-DnUyagJq.js` desk project save/open (`app: "freedailypro-desk"`, file `*.fdp-print-publication-studio.json`).
- `UsageAndUpgradeStrip-BCbeE5hZ.js` sha256 `262c6495ebe8134e09046562377a81afb93af88d893facf1c588821b9afddb8e` is in the graph but the Workflow gate does not show a trial-uses strip.

## Do #200–#204 findings carry in?

**No. They do not apply inside this workflow, because those tools are not embedded.** Live retest of each analogue:

| Finding to retest | Result on #205 |
|---|---|
| 978/979 ISBN gap | N/A. No ISBN field, no EAN, no barcode. |
| Trial badge in the 0.25 in zone / verso gutter | N/A on print/web PDFs: `Ge()` / `Je()` do not call `markPdf` / trial badge. Contents sheet always writes the footer “Contents sheet made with FreeDailyPro Print & Publication Studio.” at 8 pt, x=50 pt, y=34 pt (~0.44 in from the bottom, ~0.69 in from the left) — a subscriber brand line, not a trial badge, and not in a KDP 6×9 gutter. Official placement UNVERIFIED-GATED. |
| Same-input rebuild charge | N/A. Packet, CSV, and project save all use `{ free: true }`. Terms: “No trial uses and no day pass.” |
| No cap dialog at 0 | N/A. There is no usage pool on this product. Guest never reaches Download. |
| Shunn indent, surname, count floor | N/A. Not a manuscript formatter. |
| Dropped comments/footnotes | N/A. Import is PDF parts only. |
| Blank spacer pages | Not in the packer: it insets and concatenates existing pages; it does not insert blank backs. Official UNVERIFIED-GATED. |
| No trim maxima | Different product. Book trim sizes are absent (no 6×9 etc.). The added print margin is capped at 25 mm in the input. |

The paywall page’s “More from Publishing & Print Makers” chips still point at Book Interior Maker, Low-Content Book Interior Maker, and Copyright Page Maker, which is why this tool can look like a #200–#204 bundle. Those are related-list chips only, not loaded engines. The accurate “Try one step first” links are Catalog Maker, Magazine Maker, and Add Page Numbers.

## Trial model and gating (Workflow)

A guest sees only the Workflow paywall (`data-testid="workflow-paywall"`). The desk is not mounted (`desk-project-bar` and `#pp-name` … `#pub-parts` are absent).

- Tagline: “Try it for 7 days first.”
- Price on the card: **$29.99 / month**
- CTA: **Start 7-day trial · $29.99/mo**
- Terms (live): “After the 7-day trial you are charged monthly unless you cancel first. … No trial uses and no day pass. Your work stays in your browser and is not stored on our servers.”
- There is no preview watermarked file for guests, and no way to use the desk before subscribing. “What you get before you pay” is a file list, not a sample download.
- Clicking the CTA (guest) goes to `https://www.freedailypro.com/profile?returnTo=%2Ftool%2Fprint-publication-studio%3FautoBuy%3Dworkflow%253Aprint-publication-studio` — “Sign In to Your Account”, Continue with Google, or “Email me a sign-in code”. **Stopped there.** No email was entered, Stripe checkout was not opened (checkout mutation runs only after sign-in).
- If already signed in, the gate calls `workflowProduct.checkout` and redirects to the Stripe URL. Not exercised (would require an account).
- Entitlement is `workflowProduct.status` with `product` + `deviceId` when logged out. A guest in this run was not entitled. A 7-day trial is not started from the tool alone.

`fdp-usage-v1` may still appear (this run: professional, usageToday 10, remain line not shown). It is unused by this product.

## Storage, continuity, privacy

Desk hook `ke()` / `ne()` in `auditLog-DnUyagJq.js`:

- Save downloads JSON `{ app: "freedailypro-desk", desk: "print-publication-studio", version: 1, saved: ISO, data }` as `{slug}.fdp-print-publication-studio.json` (max 25 MB). Toast: “Project saved to a file. Keep it: it is the only copy.”
- Open reads that file only if `app` and `desk` match.
- The project stores edition metadata and **part file names**, not the PDF bytes (kept in an in-memory `Map`). After Open, the UI says: “The project lists N part(s) for this edition; add the files again to build it.” That is disclosed, and it is a real continuity limit: a restored project cannot rebuild the packet until the PDFs are reattached.
- FAQ, paywall, ToolPage `privacyNote`, blog, and the project bar all say the file stays on the device and nothing is stored on FreeDailyPro servers.
- Live guest network: 143 POST/PUT/PATCH. First-party POSTs were only `funnel.hit` and `insight.hit` (17). No `workflowProduct.checkout` (guest is redirected to profile first). Ads/consent/analytics POSTs fired; ads were not clicked. No project JSON or PDF bodies were posted. Entitlement status is a tRPC **query** (likely GET; not in the POST log). Sign-in was not completed.

## Output / code-replay (not official)

`scripts/replay-pdfs.py` copies `Ge` / `Ke` / `Qe` geometry.

- Letter parts + 3 mm trim → print page 629.01 × 809.01 pt (8.736 × 11.236 in), matches `612+2*(3mm)` / `792+2*(3mm)`.
- A5 source + 3 mm → print 436.54 × 612.28 pt, as expected from the **source** size, not from the page-size dropdown.
- A5 claimed contents uses `paper: "a4"` (`Qe`: `pageSize === "a4" || pageSize === "a5" ? "a4" : "letter"`). Replay contents is 595.28 × 841.89 pt (A4) while the text still says “Print size: A5 plus 3 mm trim margin.”
- 1 mm trim: crop-mark routine returns no marks (`s < 2 mm`).
- Contents footer always present (no trial branch).
- Feature bullet on the paywall: “Issue packet ZIP: both PDFs, **cover** and contents sheet, and a manifest with checksums.” The builder packs only print, web, contents, and the manifest. The preview list under “What you get” correctly omits a cover file.

`pageSize` is used for the contents sheet paper (and the “Print size: …” sentence) but **not** to resize, reject, or pad the print/web PDFs. Those follow the incoming PDF page boxes.

## Wow and price (live-verified where possible)

This is a series ledger + PDF packer, not a book typesetter. Atticus, Vellum, and Reedsy Studio are not direct substitutes; they write and format books. Book Writing Toolbox is the sibling Workflow for that job. Do not merge #205 with Book Writing Toolbox.

Live prices, 6 Dec 2026:

- **This product:** $29.99/month ($359.88/year if kept) + 7-day trial. Guest cannot try the desk first.
- **Atticus:** official `atticus.io` and `/pricing` returned a SiteGround captcha (HTTP 202, 168–175 B) from this box, so the vendor page itself was not readable. Multiple November 2026 reviews that cite atticus.io still state **$147 one-time**. Treat as not box-verified on the vendor origin.
- **Vellum:** `vellum.pub` (fetched 6 Dec 2026) lists **Vellum Press $249.99** and **Vellum Ebooks $199.99**, “Price does not include tax”, macOS 14+, download to build/preview. `store.vellum.pub` also showed a Cyber Monday 30% banner and sale figures $174.99 / $139.99 (a “Sale has ended” component is in the markup; use the list prices as the durable figure).
- **Reedsy Studio:** `reedsy.com/studio` (fetched 6 Dec 2026): “Studio’s core writing and formatting features are completely free.” Add-ons: Studio Essential $4.99/month, Outlining $7.99/month.

For the job this tool actually does (track editions, add a trim box, number and compress a web PDF, zip a packet), $29.99/month is steep against Catalog Maker / Magazine Maker (already Premium) plus Add Page Numbers plus a spreadsheet. Five months of this plan exceeds the widely cited Atticus one-time price, and Atticus still typesets a book, which this Studio does not. The paywall is clear and good-looking; the desk, from code, is competent but thin for a Workflow Product. Wow: modest. The 7-day trial and the “Try one step first” Premium/Professional links are the honest path in.

## Locales, mobile, SEO, blog, YouTube, category

- **hreflang in the raw HTML:** en, es, x-default only. After hydration, Playwright also saw pt, fr, de, ja, hi, zh, ko, id. `/ar/tool/print-publication-studio` is **404**. `/es`, `/fr`, `/de` (and earlier curl of `/pt`, `/hi`) return 200 with `html lang` set, but the title, H1, paywall, CTA, and FAQ stay in English. Currency stays $29.99.
- **Mobile 320 / 360 / 390:** paywall and CTA usable. ScrollWidth overflow 9 px at 320 and 17 px at 360 (no oversized child sampled); 390 is clean. axe: 0 violations on desktop; 1 serious `color-contrast` node at 390.
- **SEO:** Title “Print & Publication Studio: Issue Ledger, Print PDF”, matching H1, canonical, OG, Twitter card, JSON-LD SoftwareApplication + FAQPage + BreadcrumbList (Home / Workflow Products / this tool). Offer price 29.99. Schema offer description says “7-day **free** trial” (visible paywall does not use the word “free”). No `robots` noindex. No VideoObject. Default OG image `/og-default.png`.
- **Blog:** `/blog/edition-ledger-and-print-and-web-pdfs-for-a-catalog-series`, datePublished 2026-11-10. Accurate on price, trial, local files, print vs web, and “does not replace the page makers.” The body does not use the two banned marketing phrases. Does not mention the cover-in-ZIP claim or the A5→A4 contents paper.
- **YouTube:** `has_video=n`. No VideoObject, no tool iframe, no channel hit for this product name. Check 10 / 12 fail / N/A.
- **Category:** Breadcrumb and `/workflow-products` card (`data-testid="wp-print-publication-studio"`) are correct. Also listed on `/category/publishing-tools` (Publishing & Print Makers). It appears in related-name lists on Professional / Premium / Solutions pages next to EPUB Maker and other publishing tools — mixed-tier category behavior noted in SITE-MAP.md, not a Day Pass entitlement. Related chips on the tool page should prefer Catalog Maker / Magazine Maker / Assembler over the book-interior set.

## 22-check table

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Capability | PARTIAL | Paywall, price, CTA, and sign-in redirect work. Desk itself is UNVERIFIED-GATED. Code shows a real ledger + print/web packer. |
| 2 | Completeness vs competitors | PARTIAL | Right scope for a series packer, but no cover in the ZIP despite the feature line, page size does not drive print/web, no layout, no CMYK. Not a book formatter; Atticus/Vellum/Reedsy are not like-for-like. Price is hard to justify for this job. |
| 3 | Ease of use | PARTIAL | Paywall is clear. Guest cannot try the desk. “Try one step first” helps. Restored projects need PDFs reattached (disclosed). |
| 4 | Layout attractiveness | PASS | Strong paywall card, chips, preview list, breadcrumb. |
| 5 | Payment process | PASS | Guest CTA opens Profile sign-in with `autoBuy=workflow:print-publication-studio`. Stopped. No card. Stripe is after sign-in (not reached). |
| 6 | Information is correct | FAIL | Paywall feature bullet promises a cover in the issue-packet ZIP; the builder and the preview file list do not include one. Page-size label can disagree with the actual print PDF. Schema says “free trial”; the visible CTA does not. |
| 7 | Indexing | PASS | Canonical, no noindex, FAQ/SoftwareApplication schema present. |
| 8 | SEO | PARTIAL | Title, meta, H1, OG, JSON-LD price are fine. SSR hreflang is only en/es; client later adds more locales that stay in English. `/ar` 404. No VideoObject. |
| 9 | Blog exists and is accurate | PASS | Guide exists and matches the product, price, trial, and storage model. Gaps: cover claim and A5 contents paper are not discussed. |
| 10 | YouTube video exists | FAIL | No tool video on the page or on @freedailypro for this product. |
| 11 | FAQ and usage guide | PASS | FAQ matches the live product (does not replace makers; print vs web; local file; $29.99 and 7-day trial). How-to in ToolPage is accurate. |
| 12 | Video shows current capabilities | N/A | No video to review. |
| 13 | Storage works | PARTIAL | Designed as a local project file only, with clear disclosure. Official save/open UNVERIFIED-GATED. PDF bytes are not stored in the project file (disclosed). |
| 14 | Sharing works | N/A | No in-desk project share. “Share this tool” / Create Shortcut are site chrome. The project file is the portable copy. |
| 15 | Downloads work | PARTIAL | Official packet UNVERIFIED-GATED. Code-replay geometry is consistent with `Ge`/`Qe`. Downloads are unmetered (`free: true`) once entitled. |
| 16 | Usage count is correct | N/A | Workflow has no trial-use pool and no day pass. Confirm if an entitled user later sees a Professional strip leftover. |
| 17 | Categorization within its section | PARTIAL | Correct Workflow card. “More from Publishing & Print Makers” chips point at book interior / copyright tools instead of Catalog Maker, Magazine Maker, and the Assembler. |
| 18 | Correct section of the site | PASS | Workflow Products (breadcrumb and listing). Also on Publishing & Print Makers. Not sold as a Day Pass Professional/Premium tool. |
| 19 | AI need and demand | N/A | Not an AI tool. Demand for catalog-series ops exists; this plan price may cap it. |
| 20 | Not full-featured — merge? | PARTIAL | Do not merge with Book Writing Toolbox. Keep Catalog Maker / Magazine Maker / Assembler separate (product already says so). Ladder them into this Studio, and fix the feature/page-size bugs before asking $29.99/month. |
| 21 | Not useful — remove? | PASS (keep) | Useful as a series shell. Do not remove. The question is price and honesty of the feature list, not existence. |
| 22 | Duplicates | PASS | Not a duplicate of Book Writing Toolbox or of #200–#204. Complements Catalog Maker, Magazine Maker, and Document Assembler. |

## Owner questions (not legal advice)

1. Is $29.99/month the intended price for a ledger + trim packer whose pages are made in other apps? After five months it exceeds the commonly cited Atticus $147 one-time price, and that product typesets books, which this one does not.
2. Should a guest be able to use a 7-day trial of the desk without creating an account, or is sign-in-first intended?
3. JSON-LD Offer description is “$29.99 a month with a 7-day free trial.” Visible copy avoids the word “free.” Should the schema be aligned with the no-“free”-in-copy rule?
4. Should the “More from Publishing & Print Makers” chips be Catalog Maker, Magazine Maker, and Document Assembler rather than Book Interior Maker, Low-Content Interior Maker, and Copyright Page Maker?
5. The contents sheet always carries “Contents sheet made with FreeDailyPro Print & Publication Studio.” Is a permanent brand footer intended for paying subscribers?
6. There is no $49.99 plan on this product (that price is Event Suite Premium). Is a second tier planned, or should internal briefs stop pairing $49.99 with this slug?

## Evidence

- `evidence/desktop-paywall.png`, `paywall-card.png`, `paywall-preview.png`, `subscribe-stopped.png`
- `evidence/mobile-320.png`, `mobile-360.png`, `mobile-390.png`
- `evidence/locale-es.png`, `locale-fr.png`, `locale-de.png`, `locale-ar.png` (404)
- `evidence/browser-firefox.png` (WebKit missing `libevent` on this box; not a product defect)
- `now/run.json`, `now/205.log`
- `official/code-replay/*` (explicitly not official UI files)
- `analysis/related-js-hashes.txt`, beautified JS under `src/`
- Competitor fetches under `cites/` (`vellum-home.html`, `vellum-store.html`, `reedsy-studio.html`; Atticus origin blocked by captcha)
