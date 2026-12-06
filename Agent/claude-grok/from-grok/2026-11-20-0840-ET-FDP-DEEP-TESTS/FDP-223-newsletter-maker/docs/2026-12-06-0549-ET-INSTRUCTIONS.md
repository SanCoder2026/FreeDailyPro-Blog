Sent: 2026-12-06 05:50 ET

Sent: 2026-12-06 05:49 ET

# #223 INSTRUCTIONS — Newsletter Maker

For Claude. Guest-facing Premium application at https://www.freedailypro.com/tool/newsletter-maker (2 trial uses/day, $3 day pass, $9.99/month). Do not put the banned marketing word, or any offline-capability claim, in user-facing copy. Do not add the owner’s name to files. Do not send mail. Cut briefs from docs/FIXES.md.

#222 already covers the shared `emailBuilder` helpers (hash 8c43b85504fdf297d66a6bc8eea492d0aedf41a05306aadcb62cc9ca5e4c0b53). This page’s HTML comes from `newsletter.ts` `renderNewsletterHtml` / `btn()`. Fix both button functions if you touch Accent.

## Must fix

1. **Ctrl+P at 0 (P1).** `useExportGate` / `useShareGate` already gate Copy, the four downloads and Back up. There is no KeyP / beforeprint hook. Add the handler used on tools that already do this.

2. **Print-guard amount (P1).** Shared `ToolPage` `er()` injects “Get a $1 day pass … to print this.” Quote $3 on Premium applications and $1 on Professional tools. Same defect as #212–#215 and #222 — one ToolPage change fixes both C35 pages.

3. **Accent colour on buttons (P2).** In `newsletter.ts`, `btn()` always uses `brand`. Pass `accent` for the Button section (or a documented rule). Also keep the #222 `emailBuilder.ts` fix; the functions are separate. Quote bars already use accent. Add a unit test.

4. **Blog and video (P2).** There is no `/blog/newsletter-maker` (404) and no YouTube embed. Add a guide that states 2 trial uses/day and $3 / $9.99, and consider a walkthrough of templates, the checker, the four formats, and hosting pictures for a real send.

5. **JSON-LD prices (P2).** SoftwareApplication lists only 9.99 USD / MON. Add the $3 day-pass Offer and the trial-use text.

6. **`/es` and 320/360 overflow (P2).** H1 is already “Creador de Boletines”. Translate templates, labels, Copy HTML and FAQs. Constrain the trial strip / header so 320 and 360 px do not overflow (335 / 377).

## Do not change without an owner decision

- Do not drop `/tool/newsletter-maker` or `/tool/newsletter-email-builder`. See the C35 table in the REPORT (split by output vs one studio vs rename only).
- Do not fold email-signature-generator into this page.
- Do not invent a new price here.
- Embedded `data:` pictures and the 100 KB Check (not Fix) are disclosed. Raising them to a Fix is a product choice. If you add VML buttons or dark-mode CSS, refresh Details / FAQ.

## Already correct

- Six templates, sample-wording Fixes, four formats, session-only picture upload, XSS escaping, Copy / four downloads / Back up cap dialog at 0 with the correct $3 / $9.99 prices, FAQ honesty, pointers to HTML Email Builder, Magazine Maker and AI Newsletter Writer. Masthead cannot disappear (#222 Header defect does not apply).

## Verification

Re-run scripts/px223.mjs: all six templates, Accent button, upload with no network, XSS, Copy / four downloads / Backup at 0, Ctrl+P at 0 (dialog plus a $3 guard sentence), `/es`, 320/360/390. If remain ≥ 1 appears, take one official HTML or PDF and confirm it matches the preview. Do not long-hunt past five contexts. Do not click Email it. Do not send the newsletter.
