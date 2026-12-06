Sent: 2026-12-06 07:12 ET

# test-cases.md — #233 Social Post and Carousel Maker

Reusable cases. Scripts: scripts/px233.mjs.

| ID | Input | Steps | Expected |
|---|---|---|---|
| TC-TIER | Guest, live page | Read strip and `usage.check` | Premium, 2/day, $3, $9.99; JSON-LD may lag (Offer is only 9.99 today). |
| TC-PREVIEW-0 | remain 0, default deck | Inspect `#sc-canvas` / `data-testid="sc-canvas"` | Today: 1080×1350 full-res at 0 (P1 defect). After the fix: watermarked or downscaled, or a use is taken. |
| TC-FORMATS | Each format option | Change Format, read canvas and facts line | ig-portrait 1080×1350; square 1080×1080; linkedin-doc 1080×1350; landscape 1200×628; story 1080×1920. |
| TC-SPLIT | Paste with blank lines and `---`, 21 blocks | Replace my slides with these | First is cover; list detection for `-` / `1.` lines; max 20 slides. analysis/split-slides.json. |
| TC-CAP20 | Start at 3, click Add slide past 20 | Add until toast | Stays at 20; toast “Twenty slides is the most a carousel holds.” |
| TC-LONG | Very long heading and body | Watch warnings | Notice: “the text is too long for the slide, so it is small or runs over.” |
| TC-UNI | Devanagari, emoji, CJK, Arabic in heading | Preview canvas | Glyphs render (evidence/preview-unicode.png). |
| TC-XSS | `<script>alert(1)</script>` in heading | Preview | Painted as text; no script dialog. |
| TC-TYPO | Overlay typo set | Fill and blur | See typo-overlay.json; `1e9` must not be accepted as a number (P2 today). |
| TC-EXPORT-0 | remain 0, click PDF, ZIP, This slide as PNG | Watch dialog, downloads, toasts | Cap dialog $3 / $9.99, no file, no “Downloaded” toast. |
| TC-PRINT | remain 0, print stylesheet / Ctrl+P | Inspect @media print | Guard present; on Premium it must quote $3 (quotes $1 today). |
| TC-BRAND | BrandBar visible | Load brand file (optional, if a kit is in the profile) | Colours and logo apply. Load itself is not a metered export. |
| TC-PRIVACY | Edit slides, change formats | Network log | No slide text or image POST to an AI or upload API. |
| TC-MOBILE | 320 / 360 / 390 | scrollWidth, axe | No overflow; no critical axe. Today: overflow at 320/360; tablist axe at 390. |
| TC-ES | /es | lang, title, H1, PDF button | Translated. Today: lang=es, copy still English. |
| TC-BLOG-YT | /blog/social-carousel-maker; page embed | 200 + accurate prices | Today: blog 404, no video. |
