Sent: 2026-12-06 12:59 ET

Sent: 2026-12-06 12:57 ET

# FDP-267 emoji-unicode-converter — FIXES (single file)

Live URL: https://www.freedailypro.com/tool/emoji-unicode-converter
Listed: Professional, Text & Writing, cluster C22 (absorbable:text).
Shell: own EmojiUnicodeConverter on ToolPage + UsageAndUpgradeStrip + copyText. Not the ffmpegEngine audio shell. Not a shared “text-tool” worker beyond those page chrome pieces.
Uses spent this test: 0. Remain was 0 on load. Script never typed, never clicked Copy, never called usage.log / usage.check directly. Page itself did one usage.check (allowed:false, usageToday:10, limit:10, tier:professional).
Live prices: Trial 10 uses/day, Day Pass $1, Pro $4.99/month. Premium $3 / $9.99 not on this page.

## P1

P1-1. Item (c) — full converted output is visible at remain 0.
The box is pre-filled with 😀🚀❤️. The three cards (Grinning Face U+1F600, Rocket U+1F680, Red Heart U+2764 U+FE0F with “2 code points joined into one character”) including HTML decimal/hex, JavaScript, UTF-16 pairs, CSS, Python, and UTF-8 bytes are all on the first paint, plus 21 Copy buttons. The cap only runs inside the Copy handler (`await logUsageNow("copy") && copyText(...)`). Viewing, selecting, and OS-copy of the already-rendered rows is not gated. Cite: 2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md and FDP-FIXES-ADDENDUM-219-239. Fix: do not pre-fill encodings at remain 0 (empty box, or a sample-only teaser that is not the real rows). Run the cap before any card is shown for a new input, and keep the Copy gate.

P1-2. Item (a) — Chromium print at remain 0 visually leaks “Share this tool.”
Print CSS exists (`body * { visibility: hidden }`, `body::before` with the $1 day-pass line). (b) is PASS: the guard is $1 on this Professional page. Chromium print-at-0 still shows the Share button at the bottom of the page. Firefox print is almost clean (guard plus a small caret). This is the same print-guard hole as the later audio tools, with a smaller leak because this page has no FileDropZone. Fix: hide Share (and any other remaining chrome) under the print media query, not only `body *` visibility.

## P2

P2-1. YouTube WmGKI6vwXTo (71 s, upload 2026-09-23, 7 views at test) is stale and uses “free.”
Title: “How to Use Emoji to Unicode / HTML Converter – Free Step-by-Step Walkthrough.” Description invites viewers to “Try … free,” “Free daily uses,” and “the next free tool.” Tags include “free online tools” and, wrongly, “PDF tools.” The walkthrough shows an Animation & Avatars breadcrumb (live is Text & Writing), a “10 free uses daily” / Pro chip, an empty field with a green action control the live page does not have, and older “What is this tool?” copy that only mentions HTML and JS. JSON-LD VideoObject name does not match the YouTube title; uploadDate is 2026-09-22; duration is null. Re-record against the live Text & Writing page, drop “free” from the title and description, and keep JSON-LD in sync.

P2-2. No Details, Privacy, or Limitations section on the tool page (expanders are only About, How to use it, Common questions, Guides). Add a short Details block: in-browser only, no upload, no decode/round-trip, typo N/A (there are no numeric fields), and the trial / $1 / $4.99 line.

P2-3. FAQ is a single question (official count 1). Cover decode (there is none), invalid code points, ZWJ/flag/keycap/FE0F clustering, and that the preview is shown even when the trial is used up (until P1-1 is fixed).

P2-4. All six live locale H1s and titles stay English “Emoji to Unicode / HTML Converter.” `/ar` and `/he` are 404 (dir still ltr). Translate H1/title at least, and either ship RTL pages or drop any claimed RTL coverage.

P2-5. Horizontal overflow at 320 (scrollWidth 329) and 360 (377). 390 is clean.

P2-6. Blog `/blog/emoji-unicode-converter` (17 Oct 2026) is honest about CMS stripping, FE0F hearts, and the seven copy rows, but it never states $1 / $4.99 / 10 uses. Add the live prices.

P2-7. Related-tools strip on the page is “Word & Character Counter, Case Converter, Paraphraser / Rewriter.” Footer also links C22 siblings (html-entity-converter, string-escape, emoji-picker, base64, …) with empty link text. Surface emoji-picker and html-entity-converter in the visible related row.

P2-8. Isolated U+D800: the unicode row would report U+D800 while UTF-8 bytes become EF BF BD (TextEncoder replacement). Document or normalize the two columns. Not exercised on the live page (no uses).

## P3

P3-1. Banned-word flags on the usage strip (free-token, ad-free, unlimited). Cite the flags only; do not quote the chip text. Same family of chips as other Professional tools.

P3-2. SoftwareApplication JSON-LD offer is $4.99 / month only; it does not mention the $1 day pass or the 10-use trial.

P3-3. “More from Text & Writing” does not mention other C22 encoding tools (see P2-7).

## Item (a) / (b) / (c)

(a) FAIL / P1 — Chromium print at remain 0 shows “Share this tool” under the $1 guard. Firefox almost clean.
(b) PASS — print-guard copy uses $1, not $3, on this Professional page.
(c) FAIL / P1 — full default conversion (three cards, all formats, official names, 21 Copy buttons) is visible at remain 0 with no typing and no Copy click, and no usage.log.

## CLAUDE MUST

1. Gate visible encodings at remain 0: empty box or a sample teaser only; never the full U+ / HTML / JS / UTF-8 rows and Copy buttons for real input (including the default 😀🚀❤️). Keep the Copy `logUsageNow` gate, but do not treat it as the only gate.
2. Do not regress grapheme clustering (ZWJ family/profession, skin, flags, keycaps, FE0F) or the seven escape formats; the live default already matches a local Intl.Segmenter oracle.
3. Fix Chromium print so Share (and any leftover chrome) does not appear at remain 0. Keep the guard $1 on Professional pages.
4. Re-record YouTube; remove “free” from the title and description; fix the category and the old convert-button chrome; align VideoObject JSON-LD.
5. Add Details / Privacy, expand the one-question FAQ, translate locale H1s, and either ship `/ar` `/he` as RTL or stop implying they exist.
6. Do not merge this into html-entity-converter. The job is emoji graphemes + official names + multi-format escapes. Link html-entity-converter and emoji-picker from the related row. Official C22 note (“Keep for SEO… Low priority for deep testing”) is about cluster priority, not a merge into one encoder.

## Status

DONE. Uses spent: 0. Zip: /workspace/deep/zips/FDP-267-emoji-unicode-converter-2026-12-06.zip
