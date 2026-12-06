Sent: 2026-12-06 03:52 ET

Sent: 2026-12-06 03:51 ET (America/New_York)

# FDP-209 Book Description HTML Formatter — `kdp-description-formatter`

Live URL: https://www.freedailypro.com/tool/kdp-description-formatter
Category: Publishing & Print Makers, C39. Professional tool, 10 trial uses/day, $1 Day Pass, $4.99 monthly.
Test window: 6 Dec 2026, about 03:43–03:51 ET (America/New_York). Box clock is UTC; prefixes use TZ=America/New_York.
Guest only. No Admin, no payment completion, no API/MCP, no ad clicks. Owner name is not in this pack.

## What it is

A live formatter with two modes: Plain text to HTML (markdown-like markers for bold, italic, underline, lists, and headings) and Clean existing HTML (keep the allow-list, map divs to paragraphs and h1–h3 to the chosen heading size, strip every attribute, drop script/style with their content). It shows a store-style preview, a character count against a 4,000 limit, and a Copy HTML button. There is no download and no book-project bar on the live page (catalog `tools.csv` still lists gated:project and print).

Engine: `kdpDescription.ts` (sha256 `8faa5e0618671686b3ca8ef1c8077eb21694b2a95cbf1580b80a3174ac72b107`). UI: `KdpDescriptionFormatter-CFkm7k26.js` (sha256 `f8ff4d6ee0b8401221b3d66f70a801892a0b77eb3c48dba98681e4f641e01a08`), source `KdpDescriptionFormatter.tsx`. The tag list in code is `p, br, b, strong, i, em, u, h4, h5, h6, ul, ol, li`. The limit constant is `DESCRIPTION_LIMIT = 4000`, and `descriptionStats` counts `Array.from(html).length` (the HTML you would paste, tags included).

Official KDP help, English, fetched 6 Dec 2026: [Write a Book Description](https://kdp.amazon.com/en_US/help/topic/G201189630) (`cites/kdp-G201189630.html` and `cites/kdp-G201189630-extract.txt`). The documented allow-list is **12 tags**: `br, p, b, em, i, u, h4–h6, ol, ul, li`. The same page says the editor “will count all characters used, including any HTML tags,” with the example that `test` is 4 characters and bold `test` is 11 because of `<b></b>`. It also lists **Unicode emojis** among description restrictions, along with URLs, phone numbers, and email addresses. Related troubleshooting: [Fixing errors or formatting with book descriptions](https://kdp.amazon.com/en_US/help/topic/GC4VASCGNQP6LQ7L).

## Verdict

The formatter’s core job is mostly right: the official 12 tags are all kept, the 4,000 count includes tags the way KDP documents it (live 3,999 / 4,000 / 4,001 with markup matched), the Harbor Falls example preview matches the HTML to paste, Word/Docs-style mso markup is cleaned, and XSS payloads (`script`, `style`, `on*`, `javascript:` links, `img`, `svg`, `iframe`) were stripped from both the HTML and the preview (`dangerouslySetInnerHTML` is unsandboxed; the sanitizer is the defense; no execution was observed). Formatting on the page is unmetered. Copy at 0 remaining opens the cap dialog, including a hand copy from the HTML block. Description text was not seen in any POST body.

Two P1 issues can produce output KDP would reject or silently change: (1) Clean existing HTML deletes `<br><br>` when it sits immediately before another tag, which is exactly how KDP says to make an empty line — `<p>A</p><br><br><p>B</p>` becomes `<p>A</p><p>B</p>` with no change note; (2) Unicode emoji pass through with no warning, though G201189630 forbids them. A P2 set-mismatch: the tool keeps `<strong>`, which is not in the official 12-tag table (plain-text mode correctly emits `<b>`).

No confirmed P0. Most Chromium guests opened at 0 remaining (GATED). One Firefox window showed 10 remaining; official example HTML was taken from that page’s DOM (reading is unmetered; Copy was not clicked, so 10→9 charging is UNVERIFIED). Ctrl+P is not capped (no `beforeprint` hook; `ownActions: true` hides the shared print bar, and the tool has no print button).

## GATED trial pool

| Context | deviceId | remain UI | usageToday | allowed | evidence |
|---|---|---:|---:|---|---|
| desktop-1 Chromium | `6051400d-1227-49e0-a3cc-0637877e04cd` | 0 | 10 | false | strip “0 remaining today”; `usage.check` 200 `{"allowed":false,"usageToday":10,"limit":10,"isPro":false,"isAdmin":false,"tier":"professional"}` (batched with `auth.me` and `admin.access`; the test did not call an admin API) |
| hunt-3 / hunt-4 / hunt-5 Chromium | `4c9503b0-c2ff-47eb-9e8b-9ac08b7787d4`, `f2630767-4f09-4aaa-9afd-a9b1f9fe6e4f`, `80e055c1-0e93-4c96-87af-2b9401915e4e` | 0 | 10 | false | all opened at 0; 5-hunt cap reached |
| locales / mobile Chromium | new ids | 0 | 10 | false | usage-bearing Chromium contexts opened at 0; `/ar` was 404 so no usage record |
| Firefox product check | `6e357714-a870-4b66-969c-aeb7ad9fa414` | 10 | 0 | true | strip “10 remaining today”; `usage.check` 200 `{"allowed":true,"usageToday":0,"limit":10,...,"tier":"professional"}`; screenshot `evidence/browser-firefox.png`; official DOM HTML `official/firefox-sample-harbor-falls.html` |

UTC usage day `2026-12-6`. One-use-per-visit Copy and same-visit uncharged re-copy: **UNVERIFIED-GATED** (Chromium was already at 0; Firefox remain 10 was used only for an unmetered DOM snapshot). A follow-up Firefox window was not opened, after #208’s flicker to 0.

## Formatter results (live UI + independent recompute)

| Case | Expected | Live / engine |
|---|---|---|
| Official tag set vs G201189630 | `br p b em i u h4-h6 ol ul li` | Core 12 **MATCH**. Tool also keeps `<strong>` (not in the official table) |
| KDP count: `test` = 4, `<b>test</b>` = 11 | Tags included | **MATCH** (`descriptionStats`) |
| 3,999 / 4,000 / 4,001 HTML with `<p><b>…</b></p>` | At-limit silent; 4,001 warns “1 characters over the 4,000 limit” | **MATCH** live: `3,999 / 4,000`, `4,000 / 4,000`, `4,001 / 4,000` plus the over note |
| Harbor Falls example (tool “Try an example”) | Bold hook, paragraph, three bullets, italic close; preview matches code | **MATCH**. Official HTML 312 characters, 241 visible, 43 words. sha256 `81845b041b9f66bcf7aed5cbef086b0794ffc285c7143ec6b635b6ef9fd2edef` |
| Nested lists in plain text (`- outer` / indented `- inner`) | Structure preserved or called out | Flattened to two top-level `<li>` (P2). HTML-mode nested `<ul>` is kept |
| Soft line break, numbered list, `#` heading → h4/h5/h6 | `<br>` inside `<p>`; `<ol>`; chosen heading | **MATCH** |
| Smart quotes, em dash, CJK, RTL | Preserved | **MATCH** (`“Hello” — 你好 عالم`) |
| Unicode emoji | KDP forbids “Unicode emojis” — warn or strip | **FAIL** — `😀` kept in output, no warning (P1) |
| URL / `<a href>` | Warn; drop the tag, keep text | **MATCH**. `javascript:` links become plain text |
| `<script>`, `<style>`, `onclick`, `<img onerror>`, `<svg onload>`, `<iframe>` | Stripped; preview must not run them | **MATCH**. `window.__xss` stayed 0; preview nodes had no event attributes. Preview is not an iframe sandbox |
| Word / mso paste (`MsoNormal`, span styles, comments, `<o:p>`) | Tags gone, words kept | **MATCH** — `<p>Hello from Word</p>` |
| `<p>A</p><br><br><p>B</p>` | Keep the empty line KDP documents | **FAIL** — cleaner regex `.replace(/<br><br>(?=<)/g, "")` drops it with no change note (P1) |
| `<h2>` / `<div>` | Map to chosen heading / `<p>` | **MATCH** |
| Raw HTML typed in Plain text mode | Escaped and warned | **MATCH** |
| Numeric typo set | N/A — only selects and a textarea | N/A |

## Charging, copy, print, privacy

`useLogToolUsage(output, undefined, { ownActions: true })` is used. `blocked` is always false, so the tool stays on screen at 0 remaining (reading and formatting are unmetered). Copy goes through a patched `navigator.clipboard.writeText` and a `copy` event listener. At remain 0, the Copy HTML button opened the cap dialog (“copying needs a pass… today’s 10 trial uses”). After dismiss, a banner said copying was not done. A second Copy click in the same visit also opened the cap (0 usage.log POSTs). Selecting the HTML block and pressing Ctrl+C at 0 also opened the cap. The button’s `catch` toast still says “Copy was blocked by the browser. Select the HTML and copy it by hand,” which sounds like a bypass even though hand copy is gated (P2 copy).

Ctrl+P in an isolated visit at 0 did not open the cap. ToolPage has no `beforeprint` / KeyP hook; the shared result bar’s Print button is hidden because `ownActions` is true, and this tool has no print control of its own. Catalog still lists print.

Privacy: 0 POSTs contained Harbor Falls, XSS fixtures, or Word paste text (`analysis/privacy-posts.json`). Conversion is on-device; session keys are `kdpd-mode`, `kdpd-text`, `kdpd-html`, `kdpd-heading`. The FAQ “Is my description uploaded? No…” matches what was observed. The page badge says files are not stored and the work runs on the device. This pack does not claim the product runs without a network connection.

Cap dialog and on-page offers state $4.99 monthly and $1 Day Pass. JSON-LD SoftwareApplication Offer is `$4.99` / month only.

## SEO, blog, locales, YouTube, mobile

Title: “KDP Book Description HTML Formatter: Bold, Lists, Preview”. H1: “Book Description HTML Formatter”. JSON-LD: WebSite, Organization, SoftwareApplication, FAQPage, BreadcrumbList. hreflang: en, es, pt, fr, de, ja, hi, zh, ko, id, x-default. FAQ answers on tags, 4,000 counting (tags included), cleaner behavior, and privacy are accurate; the tags FAQ says the tool “keeps exactly that set” while the set in code also includes `<strong>`.

Dedicated blog `/blog/format-kdp-book-description-html` (200, dated October 26, 2026) exists and links the tool; the tool page itself links `/blog/publishing-platform-picker-kdp-ingramspark-bn-lulu` and `/blog/book-writing-toolbox` instead. The dedicated post does not state the 10/day Professional pool or $1 / $4.99. Worked-example wording (plain text to HTML, bold first line, bullets, 4,000 check) MATCHES the live tool. The Harbor Falls sample is in the product, not pasted as raw HTML in the post.

`/es` and `/fr` return 200, set `lang`, and keep the English H1 and body. `/ar` is 404 (hreflang does not list ar). YouTube: footer `https://www.youtube.com/@freedailypro` only — no tool walkthrough (tools.csv `has_video` empty). Mobile overflow: 320 = 9 px / 1 control; 360 = 17 px / 3 (including Feedback); 390 = 0. axe: 390 clean; one desktop session reported a single serious color-contrast node that was not present on a shorter follow-up load.

## Duplication and competitors

Keep this tool separate from Markdown HTML Converter, Markdown Editor, Text Cleaner, and Book Writing Toolbox. Those are general markup or manuscript tools. This one is a KDP/store allow-list cleaner with the documented 4,000 HTML-length check and a paste-ready preview. The blog already points authors to the toolbox and the markdown converter for neighboring jobs.

Kindlepreneur’s [Amazon Book Description Generator](https://kindlepreneur.com/amazon-book-description-generator/) (fetched 6 Dec 2026) is a WYSIWYG + optional AI writer with Amazon / Barnes & Noble / Kobo presets (unsupported controls are grayed out). Author Central is Amazon’s signed-in dashboard editor (product description and editorial reviews), not a public formatter. This tool is complementary: a pre-paste cleaner you can use without those accounts. Gaps versus Kindlepreneur: no multi-store tag matrix, no toolbar editor, no AI draft. Gaps versus live KDP help: emoji silence, `<strong>` kept, `<br><br>` dropped in clean mode.

## 22-check table

| # | Check | Result |
|---|---|---|
| 1 | Load / desktop | PASS |
| 2 | Core accuracy vs live KDP help | PARTIAL (count and core 12 tags MATCH; `<br><br>` drop and emoji silence are P1; `<strong>` is extra) |
| 3 | Inputs / typo set | N/A (no numeric fields; mode and heading are selects) |
| 4 | Output / preview quality | PARTIAL (round-trip MATCH; clean mode can silently lose blank lines) |
| 5 | Charging (one use per visit) | PARTIAL (Copy at 0 capped, no usage.log; 10→9 and same-visit uncharged recopy UNVERIFIED-GATED) |
| 6 | Cap at 0 including Ctrl+P | FAIL (Copy and hand-copy from the HTML block cap; Ctrl+P does not) |
| 7 | Privacy (text leaving the device) | PASS |
| 8 | Blog / FAQ examples | PARTIAL (FAQ and blog behavior MATCH; blog omits 10/day and $1/$4.99; dedicated post is not linked from the tool page) |
| 9 | SEO / JSON-LD | PARTIAL (solid types and hreflang; Offer is $4.99/month only) |
| 10 | YouTube | FAIL |
| 11 | Mobile 320 / 360 / 390 | PARTIAL (390 clean; 320/360 slight overflow) |
| 12 | Ads | N/A (not clicked) |
| 13 | Locales | PARTIAL (`es`/`fr` lang set, English body; `/ar` 404) |
| 14 | Auth walls | N/A |
| 15 | Pricing copy | PARTIAL (tool strip and cap dialog have 10/day, $1, $4.99; blog silent; JSON-LD monthly only) |
| 16 | Accessibility | PARTIAL (390 axe 0; one earlier desktop color-contrast) |
| 17 | Performance | PASS |
| 18 | Console / stability | PASS |
| 19 | Network-independence claims | N/A |
| 20 | Duplication (converters / toolbox) | PASS — keep separate |
| 21 | Related C39 tools | PASS — keep the ladder (cover, estimator, spine, ISBN, royalty) |
| 22 | Completeness vs Kindlepreneur / Author Central / live KDP | PARTIAL (complementary; official-help gaps above) |

## Owner questions

- Should Clean existing HTML turn `<strong>` into `<b>` so paste-ready output stays inside the 12 tags on G201189630 (fetched 6 Dec 2026)?
- Should the tool warn, or refuse Copy, when the text contains Unicode emoji — and should phone numbers and email addresses get the same kind of warning already used for URLs? KDP lists all of these under book-description restrictions on that page.
- Should the cleaner stop deleting `<br><br>` before a following tag, so the empty line KDP documents can survive a clean?
- Should the tool page link `/blog/format-kdp-book-description-html`, and should that post state the 10/day Professional pool and $1 / $4.99?
- `tools.csv` lists gated:project and print, but the live page has no project bar and no print button. Align the catalog, or add those actions?
- When Copy is blocked at 0 remaining, the toast still says to select the HTML and copy it by hand, even though a hand copy is also capped. Change that toast?
- Ctrl+P is uncapped (no print hook, and `ownActions` hides the shared print bar). Should print be gated, or is Copy-only intended?
- `/ar` is 404, and `es`/`fr` (and the other hreflang locales) keep an English body. Is that intended until translations exist?
- Is a YouTube walkthrough planned for this formatter?
