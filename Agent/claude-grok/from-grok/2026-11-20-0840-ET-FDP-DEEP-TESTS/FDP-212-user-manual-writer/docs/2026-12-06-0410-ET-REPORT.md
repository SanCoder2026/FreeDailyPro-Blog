Sent: 2026-12-06 04:12 ET

Sent: 2026-12-06 04:10 ET (America/New_York)

# FDP-212 User Manual Writer — `user-manual-writer`

Live URL: https://www.freedailypro.com/tool/user-manual-writer
Category: Publishing & Print Makers, C40. Premium Application, 2 trial uses/day, $3 Day Pass, $9.99 monthly.
Test window: 6 Dec 2026, about 04:07–04:10 ET (America/New_York). Box clock is UTC; prefixes use TZ=America/New_York.
Guest only. No Admin, no payment completion, no API/MCP, no ad clicks. Owner name is not in this pack.

## What it is

A **template / structure builder, not an AI writer**. The FAQ states this plainly: “Does this tool write the manual for me? No. It formats what you enter.” There is no model name, no generation endpoint, and no tool-specific network call beyond the usual `usage.check` / `usage.log` and page assets. The 179-line UI (`UserManualWriter.tsx`) keeps a product name, a version string, and a list of heading + plain-text body sections in React state. Six starter sections ship with one-line placeholders: Overview, Getting Started, How to Use, Troubleshooting, Safety Warnings, Support. The right-hand preview adds a title block (“User Manual — {version}”), a Contents list of **section numbers** (only when there are more than two sections), and numbered headings. Line breaks in a body are kept, so numbered steps can be typed by hand.

The only export is the button **Print / Save as PDF**, which calls `logUsageNow()` and then `window.print()`. There is no DOCX, HTML, Markdown, or a generated PDF blob. There are no images, tables, rich text, reorder controls, or a project Save/Copy. Refresh restores the defaults. Catalog metadata still lists `share;save;project-file;copy;print` and “PDF”; the on-page FAQ is the accurate description.

UI chunk `UserManualWriter-CVIKJtSs.js` sha256 `7e2f771690b5afa6350c2f15cf0f2da146d6ce8ea08b301c0990b6f64b1aa21c` (5,077 bytes). It does **not** share code with the other C40 Premium tools. `catalog-maker` (`CatalogMaker-D7o4aTX4.js` sha256 `71dd2a6489dd07036eb0eb0ee094ec47ca712137067461cc58eac0780598bdd6`) and `magazine-maker` (`MagazineMaker-BJ8pj93-.js` sha256 `54086db60cabb539ebd0cb46cc09459a5cad3f28389c4e0547e988accd9a0c5f`) share `productCatalog-BgWOt2_z.js` (`f48391a4b55bc2057d0b1e5dd08ea8c0b853178f98ceb0d786fd85220daff307`). This tool does not import that module.

IEC/IEEE 82079-1 is cited, correctly, with a link to the official webstore entry https://webstore.iec.ch/en/publication/29075 (2019 edition, fetched 6 Dec 2026). The FAQ says the tool does not certify compliance. ANSI Z535 signal words (DANGER / WARNING / CAUTION / NOTICE, with the will/could and colour rules in Z535.4-2023) are **not offered**; Safety Warnings is an ordinary paragraph.

YouTube: embedded walkthrough `5f4wXqncT0A`, title “How to Write a Quick-Start Manual with User Manual Writer | FreeDailyPro”, upload 16 Oct 2026, 64 seconds. The published description still says **“10 trial usages every day.”**

## Verdict

The template does what the FAQ promises: six editable sections, a section-numbered Contents once there are more than two, preview updates, print CSS that hides the editor and sets 0.75 in margins, React-escaped XSS, and CJK / RTL / emoji / long text all rendering in the preview. Print / Save as PDF at 0 remaining opens the cap dialog (“2 Premium trial uses”, $3 / $9.99) and does not call `window.print()`. Privacy matches the copy: 0 POSTs carried the manual text.

Two P1 defects sit on charging and stale Premium copy: (1) Ctrl+P at 0 remaining does **not** open the cap dialog (no KeyP hook). A shared ToolPage print-guard then hides the manual and prints the line “Today’s trial uses are used up. Get a **$1** day pass at freedailypro.com to print this.” — the Professional price, not this tool’s **$3** Day Pass. (2) The YouTube description still advertises **10 trial usages every day** on a Premium 2/day tool. The video file itself could not be pulled (yt-dlp 429 on captions; no JS runtime for some formats), so the on-screen walkthrough is UNVERIFIED beyond the title, duration, and description.

No confirmed P0. This is not a full manual builder: no page-numbered TOC, images, tables, warranty/specs starters, ANSI panels, or DOCX/HTML/Markdown. Document360, ClickHelp, Dozuki and ScribeHow (public pages, 2026) all go far beyond this with review workflows, screenshots, or multi-format export. Against that depth, and against the richer C40 siblings catalog-maker and magazine-maker, the **$9.99 / $3 Premium price is not justified by what the tool currently does**. The page is already honest about the limits (“When not to use it”). Keep it separate from the magazine/catalog ladder; the product question is whether to deepen it or retier it.

## GATED trial pool

Premium scope uses a `:premium` suffix. UTC usage day `2026-12-6`. Limit 2.

| Context | deviceId | remain UI | usageToday | allowed | evidence |
|---|---|---:|---:|---|---|
| desktop-1 Chromium | `1b3abb6c-3899-4bce-9819-c4b0d4a3dfa1` (scope `:premium`) | 0 | 2 | false | strip “Trial: 2 uses/day · 0 remaining today”; `usage.check` 200 `{"allowed":false,"usageToday":2,"limit":2,"isPro":false,"isAdmin":false,"tier":"premium"}` (batched `auth.me,usage.check,usage.check,admin.access`; the test did not call an admin API). Print / Save as PDF opened the cap; `window.print` was not called; no `usage.log`. |
| Firefox product check | `0a7fef67-afab-478e-ab6c-775dbc7ff45c` | 0 | 2 | false | same Premium body; default six-section preview |
| hunt-3 / hunt-4 / hunt-5 | `7854ece9-…`, `d22cb5d7-…`, `f64e893a-…` | 0 | 2 | false | 5-hunt cap; no remain ≥ 1 window |
| locales / mobile | new ids | 0 (or n/a) | 2 | false | `/ar` was 404 (no usage record) |

2→1 charging and same-file re-download: **UNVERIFIED-GATED**. A first Print after the preview is already on screen is the intended unmetered path only when a use has already been taken in the visit; it is not raised as a finding. There is no Save or Copy control on this page (the FAQ is right; tools.csv is not). Official user print-to-PDF was not captured. A Playwright `page.pdf` at remain 0 is in `official/playwright-print-css-layout.pdf` (12,901 bytes, sha256 `560c4579da28ca62aeb0a3389201fa79e99ef975270b8f3990e5af6ff1e49dc3`, 3 Letter pages): it is the print-guard sheet, not a manual, and it quotes **$1**. That is layout evidence of the guard, not a metered official export.

## Manual-builder results

| Case | Expected | Live / source |
|---|---|---|
| What the tool is | Template vs AI | **Template.** FAQ and source. No model or writer endpoint |
| Default structure | Safety, specs, troubleshooting, warranty, numbered steps, images, tables, TOC with page numbers | Starters: Overview, Getting Started, How to Use, Troubleshooting, Safety Warnings, Support. No specs or warranty starters. No images or tables (FAQ). Numbered steps only if typed by hand. Contents lists **1. Heading**, not page numbers. FAQ and “When not to use it” already say this |
| Contents visibility | FAQ: only when more than two sections | **MATCH** live: hidden at 2, returns at 3 |
| Print PDF | Valid file, headings, embedded fonts, links | Browser print only. `@page { margin: 0.75in }`. Headings are `<h2>`. No hyperlinks in the Contents. Fonts are whatever the browser embeds. Official user PDF UNVERIFIED-GATED |
| DOCX / HTML / Markdown | If offered, valid files | **Not offered** |
| ANSI Z535 / IEC 82079-1 | Signal words used correctly if offered; standard wording verified live | IEC citation and webstore link **MATCH** (2019, “does not certify”). ANSI DANGER/WARNING/CAUTION/NOTICE **not offered**; typing them into Safety Warnings stays plain text, unstyled |
| XSS / long / RTL / CJK / emoji | Safe and visible | **PASS**. `<script>` and `onerror` escaped as text in the preview and Contents. 你好 / عالم / 😀 and a long wrapped overview all visible |
| Typo set on numeric fields | `4.200`, `1e9`, `10-20`, `49,99`, `-1`, `7.5` | **N/A** — there are no numeric fields. Version is unconstrained text and echoes `1e9` etc. as the version label |
| Print / Save as PDF at 0 | Cap, no print | **PASS** — cap with $3 / $9.99; `printCalled` false; no `usage.log` |
| Ctrl+P at 0 | Cap dialog (new rule: this is a defect if missing) | **FAIL** — no cap. Print-guard hides the manual and quotes **$1** |
| Save / Copy at 0 | Must cap if those controls exist | **N/A** — no Save or Copy button (FAQ: nothing is stored) |

## SEO, blog, locales, YouTube, mobile, competitors

Title: “Write a User Manual Online - Structured Template | FreeDailyPro”. H1: “User Manual Writer”. Meta description is short (tools.csv notes 77 characters). JSON-LD: WebSite, Organization, SoftwareApplication, VideoObject, FAQPage, BreadcrumbList. Offer is **$9.99/month only**. hreflang in the live DOM: en, es, pt, fr, de, ja, hi, zh, ko, id, x-default (no `ar`). Seven FAQ entries MATCH the live behaviour. tools.csv `has_blog_post` is `n`; the tool page has no `/blog/` links; candidate slugs 404.

`/es` and `/fr` return 200, set `lang`, keep an English H1 and English body. `/ar` is 404. YouTube is embedded; description stale as above. Mobile overflow: 320 = **32 px / 7** (Print / Save as PDF and Feedback); 360 = 17 px / 3; 390 = 0. axe desktop and 390: **2 critical** rules — six delete buttons with no accessible name, six section-heading inputs with no label.

Competitors, public pages 2026: Document360 (hosted knowledge base, review workflow, PDF templates), ClickHelp (single-source web/PDF/DOCX and more, from about $194/month), Dozuki (industrial work instructions, photos, versioned approval), ScribeHow (captures clicks to screenshot guides; paid export to PDF/HTML/Markdown). This tool is a one-sitting plain-text template plus the browser print dialog.

Keep #212 separate from catalog-maker, magazine-maker, and print-publication-studio. No other SOP / work-instruction writer is in the catalog. C40 ladder can stay; do not merge this into the magazine/catalog products.

## 22-check table

| # | Check | Result |
|---|---|---|
| 1 | Load / desktop | PASS |
| 2 | Core accuracy vs the tool’s own claims | PASS (FAQ and preview MATCH; it is a template, not a writer) |
| 3 | Inputs / typo set | N/A on numeric fields (none). Version is unconstrained text |
| 4 | Output quality | PARTIAL (browser print only; Contents has section numbers, not page numbers; official user PDF GATED) |
| 5 | Charging (one use per visit) | PARTIAL (Print button caps at 0; 2→1 UNVERIFIED-GATED; no Save/Copy control) |
| 6 | Cap at 0 including Ctrl+P | FAIL (Print button caps; Ctrl+P has no dialog; print-guard quotes $1) |
| 7 | Privacy | PASS |
| 8 | Blog / FAQ examples | PARTIAL (FAQ accurate; no blog) |
| 9 | SEO / JSON-LD | PARTIAL (solid types and VideoObject; Offer monthly only; meta short) |
| 10 | YouTube | PARTIAL (embedded 64 s video exists; description still says 10 uses/day; file not watched) |
| 11 | Mobile 320 / 360 / 390 | PARTIAL (390 clean; 320 overflow 32 px) |
| 12 | Ads | N/A (not clicked) |
| 13 | Locales | PARTIAL (`es`/`fr` lang set, English body; `/ar` 404) |
| 14 | Auth walls | N/A |
| 15 | Pricing copy | PARTIAL (strip and cap dialog have 2/day, $3, $9.99; print-guard says $1; video says 10/day; JSON-LD monthly only) |
| 16 | Accessibility | FAIL (axe: unlabeled delete buttons and heading fields, 6 each) |
| 17 | Performance | PASS |
| 18 | Console / stability | PASS |
| 19 | Network-independence claims | N/A |
| 20 | Duplication with other doc/manual/SOP writers | PASS — keep separate; no second manual writer in the catalog |
| 21 | Related C40 tools | PASS — keep the magazine / catalog / studio ladder; do not merge this into them |
| 22 | Completeness vs Document360, ClickHelp, Dozuki, ScribeHow; Premium price | PARTIAL — current depth does not justify $9.99 / $3 / 2 trials as a Premium Application |

## Status

DONE. Pack: `/workspace/deep/zips/FDP-212-user-manual-writer-2026-12-06.zip`.

CLAUDE MUST: cap Ctrl+P at 0 remaining (same as the Print button); change the shared print-guard string from “$1 day pass” to the correct price for the tool’s tier (Premium is $3, Professional is $1); update the YouTube description (and the video if it also says 10 uses/day) to 2 uses/day and $3 / $9.99. Then label the six delete buttons and section heading fields, reduce the 320 px overflow, and decide — as a product question — whether to deepen the template (images, tables, page-numbered TOC, ANSI panels, a real PDF/DOCX) or retier it so the price matches the depth. Add a blog only if the product stays.
