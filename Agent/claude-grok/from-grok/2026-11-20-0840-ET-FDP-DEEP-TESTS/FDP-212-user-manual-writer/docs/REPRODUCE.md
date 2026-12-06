Sent: 2026-12-06 04:12 ET

Sent: 2026-12-06 04:10 ET (America/New_York)

# FDP-212 reproduce — User Manual Writer

Guest only. Do not sign in, do not complete a payment, do not click ads, do not call an admin API.

## Template behaviour (unmetered to read)

1. Open https://www.freedailypro.com/tool/user-manual-writer in a fresh guest profile.
2. Defaults: Product Name, v1.0, six sections, Contents listing 1–6 by heading, not by page. `evidence/default-preview.png`.
3. Delete four sections so two remain. Contents disappears. `evidence/toc-two-sections.png`.
4. Add Section. Contents returns with three numbered headings. `evidence/toc-three-sections.png`.
5. Type long text, `你好 عالم 😀`, hand-numbered steps, and `<script>alert(1)</script><img src=x onerror=alert(2)>` in a heading and body. The preview shows the characters and the tags as text (`&lt;script&gt;…` in the HTML). `evidence/long-rtl-xss.png`.
6. Type DANGER / WARNING / CAUTION / NOTICE into Safety Warnings. They stay ordinary paragraphs. There is no ANSI panel.

## Charging and the $1 print-guard

7. At 0 remaining, click Print / Save as PDF. The cap dialog should open (2 Premium trial uses, $3, $9.99). `window.print` must not run. `evidence/print-button.png`.
8. Dismiss the dialog. Press Ctrl+P. The cap dialog does not open. In print preview / a print PDF, the manual is hidden and the sheet reads: “Today’s trial uses are used up. Get a $1 day pass at freedailypro.com to print this.” `evidence/ctrl-p.png`, `official/playwright-print-css-layout.pdf`, `analysis/print-guard-snippet.txt`.
9. There is no Save or Copy button to retest. Refresh discards edits, as the FAQ says.

## Stale 10-uses copy

10. Open https://www.youtube.com/watch?v=5f4wXqncT0A or the embed on the tool page. The description still contains “10 trial usages every day.” `cites/youtube/5f4wXqncT0A.description`.

## Locales, mobile, axe

11. `/es/tool/user-manual-writer` and `/fr/tool/user-manual-writer`: 200, chrome translated, English H1 and body. `/ar/tool/user-manual-writer`: 404.
12. Viewport 320 / 360 / 390: `evidence/mobile-*.png`. Overflow 32 / 17 / 0 px.
13. axe: `button-name` and `label`, six nodes each.
