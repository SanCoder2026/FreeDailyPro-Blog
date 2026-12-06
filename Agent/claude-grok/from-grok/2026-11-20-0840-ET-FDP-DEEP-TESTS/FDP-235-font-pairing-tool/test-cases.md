Sent: 2026-12-06 07:21 ET

# test-cases.md — #235 Font Pairing Tool

Reusable cases. Scripts: scripts/px235.mjs.

| ID | Input | Steps | Expected |
|---|---|---|---|
| TC-TIER | Guest, live page | Read strip and `usage.check` | Professional, 10/day, $1, $4.99. JSON-LD Offer is only 4.99 today. |
| TC-PREVIEW-0 | remain 0, click Preview CSS on a Google Fonts card | Read the `<pre>` | Today: full CSS + `@import` visible and selectable (P1). After the fix: gated or hidden at 0. |
| TC-COPY-0 | remain 0, Copy CSS | Watch dialog and toasts | Cap $1 / $4.99, 10 uses, no file, no “Copied” toast. |
| TC-COPY-FAIL | remain > 0, clipboard throws | Click Copy CSS | No use taken if the CSS never reaches the clipboard. Today: use is taken (P2). |
| TC-FONTS-CDN | Load the page | Network log | fonts.googleapis.com + fonts.gstatic.com. Typed heading/body are not in those URLs. |
| TC-LICENSE | Read FAQ “Can I use these fonts without Google's server?” | | Tells the user to self-host and check the license; no font files are bundled. Times/Arial: comment, no import. |
| TC-UNICOD | Devanagari, Arabic, CJK, emoji in Heading/Body | Look at cards | Text is drawn; fallback may be used. When not already defers language coverage to Google Fonts. |
| TC-XSS | `<script>alert(1)</script>` in Heading | | Shown as text, no script dialog. |
| TC-TYPO | Typo set | | N/A — no numeric fields. |
| TC-PRINT | remain 0, print stylesheet | | Guard present; on Professional it must quote $1 (it does today). |
| TC-MOBILE | 320 / 360 / 390 | scrollWidth, axe | No overflow; no critical axe. Today: overflow at 320/360. |
| TC-ES | /es | lang, title, H1, Copy CSS | Translated. Today: lang=es, copy still English. |
| TC-BLOG-YT | /blog/font-pairing-tool; `veh-VoRz4ZU` | Prices, flags | Blog exists (10 uses, no prices). Video exists; see video-flags.json. |
