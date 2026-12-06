Sent: 2026-12-06 03:52 ET

Sent: 2026-12-06 03:51 ET (America/New_York)

# FDP-209 reproduce steps

Tool: https://www.freedailypro.com/tool/kdp-description-formatter
Official KDP cite: https://kdp.amazon.com/en_US/help/topic/G201189630 (English, fetched 6 Dec 2026).

Guest or a fresh profile only. Do not sign in as Admin, do not complete a payment, do not click ads.

## P1 — Clean mode drops `<br><br>` before a tag

1. Open the tool. Set “What do you have?” to **Clean existing HTML**.
2. Paste exactly: `<p>A</p><br><br><p>B</p>`
3. Read “HTML to paste.” It is `<p>A</p><p>B</p>`. “What was changed” does not appear. Screenshot: `evidence/xss-brbr.png`.
4. Offline engine: `analysis/offline-clean.json` key `brbr`. The source line is in `src/kdpDescription.ts` (`replace(/<br><br>(?=<)/g, "")`).

## P1 — Emoji have no warning

1. Set mode to **Plain text to HTML**.
2. Type `A joyful 😀 ending`.
3. The HTML is `<p>A joyful 😀 ending</p>`. No source warning about emoji. Screenshot: `evidence/xss-emoji.png`.
4. Compare with G201189630 “Book description restrictions” → “Unicode emojis.”

## Official 4,000 count (passing)

1. Clean existing HTML. Paste a `<p><b>…</b></p>` block whose total length is 3,999, then 4,000, then 4,001 (see `scripts/analyze-offline.mjs` / `scripts/px209.js`).
2. Live text: `3,999 / 4,000 characters of HTML` (no over note), `4,000 / 4,000` (no over note), `4,001 / 4,000` plus “The HTML is 1 characters over the 4,000 limit.” Screenshots: `evidence/limit-3999.png`, `limit-4000.png`, `limit-4001.png`.

## XSS / mso (passing)

1. Clean existing HTML. Paste each of: a `<script>` around visible text, `<p onclick="…">`, `<a href="javascript:…">`, `<img src=x onerror=…>`, `<svg onload=…>`, and a Word-like `<p class="MsoNormal" style="…"><span>Hello from Word</span></p>`.
2. Output keeps the words, drops the dangerous tags and attributes. Preview must not run a probe. Screenshots under `evidence/xss-*.png`.

## Copy cap at 0, hand copy, Ctrl+P

1. On a guest already at 0 remaining (Chromium often is), load an example so HTML is on screen.
2. Click **Copy HTML** — cap dialog, “copying needs a pass.” `evidence/copy-after.png`.
3. Dismiss, select the HTML block, Ctrl+C — cap dialog again. `evidence/hand-copy-pre.png`.
4. In a fresh visit at 0, do not click Copy. Press Ctrl+P. No cap dialog in this test (`evidence/ctrl-p-isolated.png`). Headless did not fire `window.print` / `beforeprint`; code search found no KeyP/`beforeprint` hook for this tool.

## Official example HTML

Firefox guest `6e357714-a870-4b66-969c-aeb7ad9fa414` opened with 10 remaining (screenshot `evidence/browser-firefox.png`). The Harbor Falls example was read from the DOM only (no Copy click): `official/firefox-sample-harbor-falls.html`, sha256 `81845b041b9f66bcf7aed5cbef086b0794ffc285c7143ec6b635b6ef9fd2edef`. Same bytes were also saved from the Chromium session at 0 remaining, because reading on the page is unmetered.

## Retest notes

- Box clock may be UTC; use `TZ=America/New_York date` for prefixes and Sent lines.
- If fresh guests open at 0, record GATED with deviceId and the `usage.check` body. Do not run a long usage hunt (5 contexts max). If a Firefox (or other) window organically shows remain ≥ 1, take official output in that window. Do not open a follow-up hunt after that window is closed.
- `usage.check` may be batched with `admin.access`; that call is issued by the page, not by the tester.
