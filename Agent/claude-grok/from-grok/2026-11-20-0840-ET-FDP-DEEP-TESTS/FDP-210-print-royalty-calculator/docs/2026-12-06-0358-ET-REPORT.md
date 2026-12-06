Sent: 2026-12-06 03:59 ET

Sent: 2026-12-06 03:58 ET (America/New_York)

# FDP-210 Print Cost and Royalty Calculator — `print-royalty-calculator`

Live URL: https://www.freedailypro.com/tool/print-royalty-calculator
Category: Publishing & Print Makers, C39. Professional tool, 10 trial uses/day, $1 Day Pass, $4.99 monthly.
Test window: 6 Dec 2026, about 03:52–03:58 ET (America/New_York). Box clock is UTC; prefixes use TZ=America/New_York.
Guest only. No Admin, no payment completion, no API/MCP, no ad clicks. Owner name is not in this pack.

## What it is

A live print-cost and royalty arithmetic tool. You type a page count, a list price, and a royalty rule (a rate on the list price, or a wholesale discount). It shows printing cost, royalty per copy, a break-even list price, the price for a target royalty, copies needed to earn back an upfront cost, and a nine-row table of nearby prices. A book-project bar can save pages, list price and currency into `book.book.json`.

There is one built-in rate table: Amazon KDP black ink, Amazon.com, USD, dated **25 Oct 2026** in `printRoyalty.ts` (`KDP_US`). Color ink, other marketplaces, hardcover, groundwood paper and Expanded Distribution are not presets. Ingram / Lulu are covered only by a blank wholesale starting example (default 55% discount). The title still says “KDP, Ingram.”

Engine: `printRoyalty.ts` sha256 `6bae6af797eac671760a661f8f1ea00711b22d7f72af8db9f7e0c0c66399bd5c`. UI chunk `PrintRoyaltyCalculator-yEC6tzg0.js` sha256 `a124f53db4c926196112818a4e1f1a1b7b0d62da0f99808354669e4d1459ab42`. Lib `printRoyalty-DPIAs9Z1.js` sha256 `496cd1cf07b431e762ef1dc716b8f3ed7afc419be5c2141e76794f197a26f370`.

Official KDP help, English, fetched 6 Dec 2026:
- [Paperback Printing Cost](https://kdp.amazon.com/en_US/help/topic/G201834340) (`cites/kdp-G201834340.html`)
- [Paperback Royalty](https://kdp.amazon.com/en_US/help/topic/G201834330) (`cites/kdp-G201834330-body.txt`)

## Verdict

The Amazon.com black-ink arithmetic that the tool *does* ship is current and correct against live KDP help: 300-page regular trim is **$4.60** to print; at **$14.99** the 60% royalty is **$4.39**; KDP’s own 333-page / $15 example is **$5.00** print and **$4.00** royalty; 50% at **$9.98** earns **$0.39** and 60% at **$9.99** earns **$1.39**. Blog worked examples 1–3 (300-page regular, large trim, wholesale) MATCH the live tool.

Two P1 issues can still show the wrong money: (1) in the KDP preset, the break-even price, the “price for a target royalty,” and the nearby-price table all use the royalty rate of the list price you typed, not the rate that would apply at each candidate price — at a $12.00 list the $9.00 table row shows **$0.80** (60%) when the real 50% royalty is **−$0.10**, and the default break-even of **$7.67** would actually lose about **$0.76** a copy (true minimum at 50% is **$9.20**); the dedicated blog already describes this as a “trap,” but the calculator still displays the wrong figures; (2) the same royalty blog’s “from word count to cost” section still quotes the stale #206 80,000-word estimate of **228 / 256 / 282** pages and print costs **$3.74 / $4.07 / $4.38**, against the live estimator’s **210 / 234 / 258** and typical **$3.81**.

No confirmed P0. The tool is a starting-point calculator, not a full marketplace matrix (no UK/EU/JP/CA/AU/color/hardcover/Expanded Distribution 40% presets). Completeness versus Kindlepreneur and KDP’s own calculator is therefore PARTIAL, and that is partly by design (the FAQ says taxes, shipping, expanded distribution and min/max prices are not included).

Most guests opened at 0 remaining (GATED), including Firefox this time. Copy at 0 opens the cap dialog. Save book project downloaded at 0 with no cap. Ctrl+P is not capped. One-use-per-visit Copy is UNVERIFIED-GATED.

## GATED trial pool

| Context | deviceId | remain UI | usageToday | allowed | evidence |
|---|---|---:|---:|---|---|
| desktop-1 Chromium | `e513ed67-5a8c-489d-ab9e-e4163f16c5bf` | 0 | 10 | false | strip “0 remaining today”; `usage.check` 200 `{"allowed":false,"usageToday":10,"limit":10,"isPro":false,"isAdmin":false,"tier":"professional"}` (batched with `auth.me` and `admin.access`; the test did not call an admin API) |
| Firefox product check | `f9959010-72d7-434b-bba5-39fbb40517e2` | 0 | 10 | false | same professional body; defaults still $4.60 / $4.39 |
| hunt-3 / hunt-4 / hunt-5 | `417d531d-…`, `0c71ad5a-…`, `9be5a56d-…` | 0 | 10 | false | 5-hunt cap; no remain ≥ 1 window |
| locales / mobile Chromium | new ids | 0 | 10 | false | usage-bearing Chromium contexts opened at 0; `/ar` was 404 |

UTC usage day `2026-12-6`. Copy 10→9 and same-visit uncharged recopy: **UNVERIFIED-GATED**. Official on-screen results were read unmetered; Save at 0 produced `official/book.book.json`.

## Money results vs live KDP (G201834340 / G201834330, 6 Dec 2026)

| Case | Expected (live KDP or recomputed) | Tool / engine |
|---|---|---|
| US B/W regular 300 pp | $1.00 + 300 × $0.012 = **$4.60** (KDP example #1) | **MATCH** live $4.60 |
| Same book at $14.99 | 60% × 14.99 − 4.60 = **$4.39** | **MATCH** |
| Target $3.00 / $450 upfront | Price **$12.67**; **103** copies | **MATCH** (blog example 1) |
| Large trim 300 pp | $1.00 + 300 × $0.017 = **$6.10**; royalty **$2.89** | **MATCH** (blog example 2) |
| Wholesale 55% at $14.99, cost $4.60 | **$2.15**; price for $3 = **$16.89** | **MATCH** (blog example 3, engine) |
| Official 333 pp, $15 US B/W regular | Print **$5.00**; 60% royalty **$4.00**; Expanded 40% **$1.00** | Engine **MATCH**. No Expanded Distribution preset in the UI |
| 24–110 pp regular / large | Flat **$2.30** / **$2.84**; 111 pp **$2.33** / **$2.89** | **MATCH** live (24, 110, 111). Official tables list 110 in both the flat and per-page bands; the per-page formula at 110 would be **$2.32**. The tool and the blog use the flat band ($2.30) at 110, as the source comment describes |
| AU flat band is 24–108, not 24–110 | N/A in a US-only preset | Not implemented |
| 50% at or below $9.98; 60% at or above $9.99 (US) | 300 pp: **$0.39** at $9.98, **$1.39** at $9.99 | **MATCH** |
| Other marketplace 50/60 thresholds (£7.98/£7.99, €9.98/€9.99, CA$13.98/13.99, etc.) | Should apply if those stores are offered | Not offered |
| Color / groundwood / hardcover / UK–EU–JP–CA–AU–PL–SE tables | Live G201834340 has full tables (US standard color 72–600 pp is $1.00 + $0.0255/page regular) | Not offered as presets; custom fixed + per-page fields can be typed |
| VAT-inclusive EU/UK display | KDP adds VAT/GST to the list price the author types; royalty is on the entered list price | FAQ says tax is not included. No marketplace-specific note |
| Minimum list price | Official: based on printing cost and royalty rate. For 300 pp, cost/0.50 = **$9.20** (because $4.60/0.60 = $7.67 sits in the 50% band) | Break-even shown as **$7.67** at a $14.99 list — **FAIL** as a true minimum |
| Nearby-price table at list $12.00, $9.00 row | Real 50% royalty **−$0.10** | Live table shows **$0.80** (60%) — **FAIL**. Blog “two traps” documents this |
| “Price for $3” on a 24- or 110-page book | At 60% the tool says **$8.84**, which is in the 50% band and would earn about **$2.12**, not $3 | **FAIL** (rate not recomputed at the candidate price) |
| 23 / 829 pages; list above $250 | Warnings | **MATCH**. Calculation still runs at 23 pages (flat $2.30) with the warning on screen |
| #206 live 80k estimate 210 / 234 / 258 | Print **$3.52 / $3.81 / $4.10**; royalties at $14.99 **$5.47 / $5.18 / $4.89** | Engine MATCH for those page counts. Blog still uses 228 / 256 / 282 and $3.74 / $4.07 / $4.38 |

## Typo set, charging, privacy

`num()` is `Number(s.replace(",", "."))`. Pages: `4.200`, `1e9`, `10-20`, `49,99`, `-1`, `7.5`, `0` all rejected (“whole number from 1 to 2000”). Price: `10-20`, `-1`, `0` rejected; locale `49,99` and `9,99` accepted and computed correctly (`9,99` → 60% and $1.39); `7.5` accepted as a 50% price (valid number, royalty −$0.85); `4.200` accepted as $4.20; `1e9` accepted as $1,000,000,000 with royalty $599,999,995.40 **and** the $250 maximum warning — not blocked.

Copy at 0 remaining opened the cap dialog (“copying needs a pass”); no `usage.log`. Save book project at 0 downloaded `official/book.book.json` (418 bytes, sha256 `d7c31a4aa055162e68a9de8b509830a13a97db751b750d84b9503344e094248f`) with pages 300, listPrice `14.99`, platform `kdp`, no cap — same unmetered-Save pattern as #206–#208. Ctrl+P in this visit did not open the cap (`beforeprint` did not fire in headless; ToolPage has no KeyP hook; the shared result bar’s Print button was not separately clicked).

Privacy: 0 POSTs contained list price or royalty figures. FAQ “Is anything I type uploaded? No.” matches what was observed.

## SEO, blog, locales, YouTube, mobile

Title: “Book Print Cost and Royalty Calculator: KDP, Ingram”. H1: “Print Cost and Royalty Calculator”. JSON-LD: WebSite, Organization, SoftwareApplication, FAQPage, BreadcrumbList. Offer is $4.99/month only. hreflang: en, es, pt, fr, de, ja, hi, zh, ko, id, x-default.

Dedicated blog `/blog/calculate-paperback-print-cost-and-royalty` (October 28, 2026) is accurate on examples 1–3, states the 10-uses-a-day Professional pool and that reading is unmetered, and documents the rate-band table trap. It does **not** state $1 / $4.99. The 80,000-word section is still stale (P1). The tool page itself links `/blog/publishing-platform-picker-kdp-ingramspark-bn-lulu` and `/blog/calculate-book-spine-and-wrap-cover-size`, not the dedicated royalty post.

`/es` and `/fr` return 200, set `lang`, keep the English H1 and body, and still show $4.60 / $4.39. `/ar` is 404. YouTube: footer `@freedailypro` only (tools.csv `has_video` empty). Mobile overflow: 320 = 9 px / 1; 360 = 17 px / 3; 390 = 0. axe desktop and 390: 0 violations.

## Duplication and competitors

Keep this separate from #206 Book Page Count Estimator (words-to-pages) and #207 spine/wrap geometry. The right workflow is estimate pages, then cost, then spine — the blog already says that, but its page counts are stale. No separate ebook royalty calculator appears in `tools.csv` or TEST-ORDER; Kindle / 70% delivery fees are out of scope here.

Kindlepreneur’s [KDP Royalty Calculator](https://kindlepreneur.com/kdp-royalty-calculator/) (fetched 6 Dec 2026) covers eBook, paperback and hardcover in one tool. Official KDP “Printing Cost & Royalty Calculator” is linked from G201834340 (in-account). Third-party calculators (for example Podly, checked in public write-ups against November 2026 KDP help) already use **$9.20** as the 300-page minimum and include marketplace / ink / Expanded Distribution. This tool is complementary as an on-device arithmetic pad with a dated US B/W preset; it is less complete as a KDP pricing desk.

#207’s Lulu formula issue does not apply here: there is no Lulu (or Ingram) built-in rate table, only a blank wholesale example.

## 22-check table

| # | Check | Result |
|---|---|---|
| 1 | Load / desktop | PASS |
| 2 | Core accuracy vs live KDP help | PARTIAL (US B/W MATCH; rate-band break-even/table/target P1; marketplace/color/hardcover/ED not built in) |
| 3 | Inputs / typo set | PARTIAL (pages all rejected correctly; locale `9,99` good; `1e9` price computed with a $250 warning) |
| 4 | Output quality | PARTIAL (defaults and examples 1–3 MATCH; default break-even $7.67 is not the true minimum) |
| 5 | Charging (one use per visit) | PARTIAL (Copy at 0 capped, no usage.log; 10→9 UNVERIFIED-GATED; Save unmetered at 0) |
| 6 | Cap at 0 including Ctrl+P | FAIL (Copy caps; Save and Ctrl+P do not) |
| 7 | Privacy | PASS |
| 8 | Blog / FAQ examples | PARTIAL (examples 1–3 MATCH; 80k section stale; blog states 10/day; tool page does not link the post; FAQ break-even wording over-claims) |
| 9 | SEO / JSON-LD | PARTIAL (solid types and hreflang; Offer is $4.99/month only; title says Ingram) |
| 10 | YouTube | FAIL |
| 11 | Mobile 320 / 360 / 390 | PARTIAL (390 clean; 320/360 slight overflow) |
| 12 | Ads | N/A (not clicked) |
| 13 | Locales | PARTIAL (`es`/`fr` lang set, English body; `/ar` 404) |
| 14 | Auth walls | N/A |
| 15 | Pricing copy | PARTIAL (tool strip and cap dialog have $1 / $4.99; blog has 10/day but not those prices; JSON-LD monthly only) |
| 16 | Accessibility | PASS (axe desktop and 390 clean) |
| 17 | Performance | PASS |
| 18 | Console / stability | PASS |
| 19 | Network-independence claims | N/A |
| 20 | Duplication with #206 / an ebook royalty tool | PASS — keep separate from the estimator; no FDP ebook royalty tool found in the catalog |
| 21 | Related C39 tools | PASS — keep the ladder |
| 22 | Completeness vs official KDP calculator / Kindlepreneur | PARTIAL |

## Owner questions

- Should the KDP preset recompute the 50/60% rate at every candidate price, so the table, the break-even figure and the “price for a target royalty” cannot show a 60% result below $9.99 (or a 50% result above it)?
- Should `/blog/calculate-paperback-print-cost-and-royalty` replace 228 / 256 / 282 and $3.74 / $4.07 / $4.38 with the live estimator’s 210 / 234 / 258 and $3.52 / $3.81 / $4.10 (royalties $5.47 / $5.18 / $4.89 at $14.99), and should the tool page link that post?
- Should the product grow official presets for other marketplaces, color, groundwood, hardcover and Expanded Distribution 40% from the 6 Dec 2026 G201834340 / G201834330 tables, or stay a type-your-own-figures pad and soften the “KDP, Ingram” title?
- Should Save cap at 0 remaining, as Copy does? (Same unmetered Save as #206–#208.)
- Should Ctrl+P be gated, or is the result-bar Print button enough?
- Should scientific notation such as `1e9` in the list price be rejected, rather than computed with only a $250 warning?
- Official US tables list 110 pages in both the flat ($2.30) and per-page ($2.32) bands, and Australia’s flat band ends at 108. Is keeping 110 in the flat band the intended reading?
