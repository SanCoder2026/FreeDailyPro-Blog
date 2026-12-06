Sent: 2026-12-06 00:10 ET

# FDP-199 EPUB Checker (`epub-checker`)

**Date:** 6 December 2026 (America/New_York)
**URL:** https://www.freedailypro.com/tool/epub-checker
**Cluster:** C38 (Book interiors and manuscripts; TEST-ORDER #199, Professional)
**Live tier:** Professional Tool — 10 trial uses/day, $1 day pass, $4.99/month (Professional pool)
**Title / H1:** EPUB Checker: Pre-Check Structure and Metadata Online / EPUB Checker
**Prefix:** 2026-12-06-0002-ET-

This is a browser-side EPUB pre-check, not W3C EPUBCheck, Ace by DAISY, or Pagina EPUB-Checker (those absences were live-verified: no Ace/Pagina/auto-fix controls, no official PDF or CSV). Dropping an `.epub` is unmetered (`gateAtDownload`). The page opens the file with JSZip, runs `inspectEpub` from `epubCheck.ts`, and lists pass / warning / fail findings with a fix line. The headline is “N problems to fix”, “No failures, with warnings to review”, or “No problems found.” The official download is a UTF-8 `.txt` report (`{name}-epub-check.txt`). Copy report is a second gated action. There is no auto-fix and no store-submission button.

The engine is `EpubChecker-CG8CxJUb.js` (36,326 B, sha256 `5c275e75b8ec5e6b578e7611878b5c6e8497c3ccdd22ff6bed3ce86fa91f1314`). Package logic is inlined there (source map `epubCheck.ts`, 492 lines). Cover-size and file-size thresholds are reused from Book Writing Toolbox via `retailerCompliance-BRTQYNKe.js` (9,170 B, sha256 `3180a8c3e9ccf79bc30b8af702558e52f03e86fa77f79e9792d63b8220032722`): cover short side ≥1000 px and aspect near 1.3–2.0; file size warning above 50 MB and fail above 200 MB. The drop zone cap is 100 MB. The ZIP reader is `jszip.min-C-FLQHAz.js`.

A guest with Professional uses appeared on the fifth hunt at 00:02 EST (UTC day `2026-12-6`, remain 10, new device scope). A later follow context also opened at 10 (pool flicker). Checks of the whole corpus used 0 trial uses. Each unique Download report used 1 use. Rapid same-file re-download skipped the charge. Copy report at remain 8 used 0 uses; at remain 0 it showed the cap dialog and did not copy.

The notice, FAQ and official blog all say this is a practical pre-check, a pass does not guarantee store acceptance, and the file is not uploaded. Network capture during every drop showed no EPUB bytes, titles or paths leaving the tab (only `auth.me` GETs, funnel/insight hits, and ad/analytics). “Files never stored / Runs on your device” and “Is my book uploaded anywhere? No.” matched this run. **P0 none.**

The serious gap is the green headline. Five corpus files that EPUBCheck 5.4.0 fails were reported “No problems found” with “0 failed, 0 warnings, 24 passed” (F1). Limitations already disclose that fixed-layout, CSS and SVG schemas are out of scope, but they do not mention `META-INF/encryption.xml`, script in SVG, a `<script>` element inside `dc:title`, or spaces in package URLs.

## Official files (byte-exact)

| File | Bytes | Time (America/New_York) | Charge | Notes |
|---|---:|---|---|---|
| `V01-valid-epub3-epub-check.txt` | 2341 | 00:02 EST | remain 10→9 | Headline equivalent: 0 failed, 0 warnings, 24 passed. Valid EPUB 3 (also 0/0/0 in EPUBCheck 5.4.0). No calendar date in the report. sha256 `e07f5d27c7d764a9fe79af091bb123659e3126c8651036d8ede1123c0acb1336` |
| `B22-script-title-epub-check.txt` | 2331 | 00:02 EST | remain 9→8 | “0 failed, 0 warnings, 24 passed.” Title line is `Title: "=1+2".` (the `<script>` element was parsed away). sha256 `6e0d8ea2caa63409b34031a38fbf1d872b2f98773e8134df8082451dd0804969` |
| `B16-rtl-arabic-epub-check.txt` | 2352 | 00:05 EST | remain 10→9 (new scope) | 0/0/24. Unicode title `الميناء الهادئ` is present in the Title pass line. sha256 `abfc824ab88a1c4bb025e9accefe3875d6204919842cab9ca5bd359d62b9c81c` |
| `B15-unicode-spaces-epub-check.txt` | 2344 | 00:05 EST | remain 9→8 | 0/0/24. The path `章 1.xhtml` does not appear. sha256 `eb63c97a8d50039844b465730c5aa31c825065afd4cdee16603b712034e98c59` |
| `B18-encryption-xml-epub-check.txt` | 2344 | 00:05 EST | remain 8→7 | 0/0/24, “holds 7 files” (the extra file is `encryption.xml`, never named). sha256 `8d9be6aa6f99e6af05b2cfa1f6e70a4c3d3a4aba7be3f65eaba00fa91694a23b` |
| `B01-mimetype-compressed-epub-check.txt` | 2617 | 00:05 EST | remain 7→6 | 1 fail: mimetype is compressed. sha256 `8e102b49f33b838e3f92c3e27690b10d5ba4ad1ac950baa0664d3e511f833748` |

Eight rapid same-file clicks of the V01 report at remain 9 used **0 further uses** (38–57 ms apart). Unique reports after that continued to charge one use each, down to 0. There is no official PDF or CSV, so the visitor-local PDF date decision does not apply to the official output. Ctrl+P print CSS at remain 0 has no “Created with FreeDailyPro.com” mark (F4).

## Findings

- **P0:** none. The EPUB did not leave the browser in this capture.
- **P1:** F1 — “No problems found” / official “0 failed, 0 warnings, 24 passed” on five files that EPUBCheck 5.4.0 fails (SVG script, encryption.xml, script in `dc:title`, spaces in package paths, fixed-layout without viewport). An author can read that headline as clearance and submit a book a store will reject, or a package that carries script / a DRM stub.
- **P2:** Copy report uses 0 trial uses while remaining > 0, then is capped at 0 (F2). Generic cap sentence about removing a PDF/image mark on a `.txt` tool (F4). `.kepub` rejected; toast typo “EPUB files files.” (F3). Overflow 9 px at 320 and 17 px at 360 (F5).
- **P3:** hero “Ads-free unlimited usage” / “Ad-free unlimited use” and no Professional chip on this tool (F5); JSON-LD offer is $4.99/month only; locale pages keep the English H1 and title; `/ar/tool/epub-checker` is 404; YouTube is the channel link only (F6). The official blog is accurate on the pre-check limits and does not claim “meets KDP rules”; it also omits $1 / $4.99 (F7).

## 22-check table

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Tool loads | PASS | H1, drop zone, notice, FAQ, related strip. First probe (23:54 EST on 5 Dec) opened at remain 0; a guest with 10 uses appeared at 00:02 EST on 6 Dec (UTC day `2026-12-6`). No Playwright freeze with `serviceWorkers: 'block'`. |
| 2 | Core function | PARTIAL | Intended checks work: mimetype first/stored/content, container.xml (missing or misnamed), OPF title/language/identifier, missing manifest files, bad spine idref, no nav, unclosed tags, `&nbsp;`, broken links and anchors, missing cover, empty file, non-ZIP renamed `.epub`, EPUB 2 vs 3 (EPUB 2 always warns on a11y metadata). Gaps in F1 are not small extras — they produced a green headline. No auto-fix, no PDF/CSV, no Ace. |
| 3 | Input validation | PARTIAL | Empty file: “That file is empty.” Plain text renamed `.epub`: 1 ZIP-container fail. `.kepub` / `.mobi` are rejected with a typo’d toast and are never inspected (F3). |
| 4 | Output correctness | PARTIAL | V01 matches EPUBCheck (clean). V02 is a clean EPUB 2 with the expected a11y warning only. Broken structure cases above agree with EPUBCheck. Five false-green cases in F1. Cover 1600×2560 at 1.60:1 is reported correctly. B01 compressed mimetype is a fail here; EPUBCheck 5.4.0 reported 0 errors — the tool matches the EPUB specification and its own FAQ, so this is not a product defect. |
| 5 | Units and scale | PASS | Cover pixels and ratio come from the image header. File-size line on these tiny books was “2 KB.” Thresholds in source: warning >50 MB, fail >200 MB, drop zone 100 MB. A 50 MB payload was not packaged (zip budget). |
| 6 | Persistence | PASS | The EPUB and the report live in the tab. “Check another file” clears them. Nothing is stored after a reload, as the FAQ says. Save to Google Drive / my cloud storage is offered; sign-in was not entered. |
| 7 | Privacy | PASS | No manuscript in captured POSTs or `usage` bodies visible during checks. Claim “not uploaded, stored or logged” matched this run. P0 none. |
| 8 | Escaping | PASS | `<script>alert(1)</script>` in `dc:title` did not run (`hasScriptInDom` false). React shows the leftover text `=1+2`. The official `.txt` is plain text and contains `Title: "=1+2".` There is no CSV, so a formula prefix does not apply. The silent drop of the script element is part of F1, not an XSS break. Arabic title round-trips in the official text. |
| 9 | SEO / indexing | PASS | Indexable (no robots noindex), self canonical, 11 hreflang (en, es, pt, fr, de, ja, hi, zh, ko, id, x-default; no ar). JSON-LD WebSite, Organization, SoftwareApplication (offer $4.99/mo only) and FAQPage (5 questions). Raw sitemap includes `/tool/epub-checker` and `/blog/precheck-epub-structure-metadata-in-browser`. robots.txt allows the page. |
| 10 | FAQ / blog accuracy | PARTIAL | On-page FAQ and Limitations match behaviour for EPUBCheck, mimetype, warning vs fail, empty alt, “not uploaded,” no CSS/SVG schema, no font/media-overlay/fixed-layout rules, no repair. They do not mention encryption.xml, script, or URL spaces (F1). Official guide (24 Oct 2026) agrees and does not claim the file “meets KDP rules”; it correctly says Amazon / Apple / Kobo have extras. It omits $1 / $4.99 (F7). |
| 11 | Pricing display | PARTIAL | Hero and cap dialog have 10 uses/day, $1 and $4.99. JSON-LD lists $4.99/mo only. Hero uses “Ad-free unlimited use” / “Ads-free unlimited usage” and has no Professional chip on this tool (related cards say Premium) (F5). |
| 12 | Paywall / cap | PASS | Download report at remain 0 shows the cap dialog ($1, $4.99, shared Professional 10 uses) and does not download. Copy report at 0 also shows the cap and does not copy. No email or Stripe was submitted. The mark sentence still talks about PDFs and images (F4). |
| 13 | Trial mark | N/A | Official output is `.txt` and has no trial mark or date. Cap copy still promises to remove a PDF/image mark (F4). Ctrl+P at 0 has no official mark. |
| 14 | Sharing | PASS | “Share this tool” is present. Copy report writes the `.txt` body when uses remain. |
| 15 | Downloads | PASS | Official `.txt` reports captured byte-exact (names, hashes above). Filename is `{original}-epub-check.txt`. Unicode title is preserved. |
| 16 | Usage count | PARTIAL | Drop/check is unmetered (remain stayed 10 across 27 files), which matches owner policy that reading on the page is free. Unique Download report = 1 use. Rapid same-file skip = 8 clicks / 0 extra uses. Copy report at remain 8 used 0 uses (F2) and was capped at 0. |
| 17 | Categorization in section | PASS | Breadcrumb Publishing & Print Makers, cap “shared by all Professional Tools,” TEST-ORDER Professional / C38, and JSON-LD $4.99/mo agree. |
| 18 | Correct site section | PASS | A pre-publish EPUB checker belongs with the C38 publishing tools. Book Writing Toolbox remains the $29.99/month Workflow product (F8). |
| 19 | AI need and demand | PASS | Authors need a private, in-tab pre-check before EPUBCheck and store upload. The page does not claim to be EPUBCheck or a store acceptance certificate. |
| 20 | Merge better? | PASS | Keep the standalone Professional checker. Cross-link Book Writing Toolbox, EPUB Maker, and this page so each one says what the others add (F8). Do not fold the checker only into the Workflow product. |
| 21 | Accessibility | PARTIAL | axe (wcag2a/aa) on the open page: 0 violations, 33 passes. Labels and the unmetered report are readable at 390 px. Overflow at 320 / 360 (F5). Locale pages keep the English H1 and title. |
| 22 | Trust and claims | PARTIAL | “Not EPUBCheck,” “pass does not guarantee a store will accept the file,” and “file is not uploaded” match. The headline “No problems found” on F1 files, the cap’s PDF/image mark sentence, unmetered Copy at N, and the “files files” toast do not. |

## Suggested visible copy

- Change the green headline from “No problems found” to “No problems in the checks this tool runs.” Keep the existing line that a pass does not guarantee store acceptance.
- In Limitations, name the checks that are out of scope and that this run missed: `META-INF/encryption.xml`, script in SVG or XHTML, schema-invalid metadata, spaces or unescaped Unicode in package URLs, and fixed-layout viewport rules.
- Hero pass chips: drop “Ads-free unlimited usage” and “Ad-free unlimited use.” Show “Professional Tool” and the $1 day pass / $4.99 monthly prices only.
- Reject toast: “This tool takes EPUB files.” (drop the second “files”). If `.kepub` should be accepted, say “EPUB or KEPUB” and run the same inspect path.
- If Copy report should spend a trial use, charge it the same way as Download report when remaining is greater than 0. If it should stay unmetered until 0, say so next to the button.
- Cap dialog: when the official file is a text report, do not promise to remove a mark from PDFs and images.

## Engine and hashes

| Module | Bytes | sha256 |
|---|---:|---|
| `EpubChecker-CG8CxJUb.js` | 36326 | `5c275e75b8ec5e6b578e7611878b5c6e8497c3ccdd22ff6bed3ce86fa91f1314` |
| `retailerCompliance-BRTQYNKe.js` | 9170 | `3180a8c3e9ccf79bc30b8af702558e52f03e86fa77f79e9792d63b8220032722` |
| `jszip.min-C-FLQHAz.js` | 96608 | `ec8f9616a78e74b13467ac1a5739949669718111222f8b406f2f0492c6d554f7` |
| `UsageAndUpgradeStrip-D2z-Z5Qg.js` | 7295 | `ce39bb20507b8ff600c84dd9dd1aff760eb5c6c27aeab0c2a7b5894d7f8125b6` |
