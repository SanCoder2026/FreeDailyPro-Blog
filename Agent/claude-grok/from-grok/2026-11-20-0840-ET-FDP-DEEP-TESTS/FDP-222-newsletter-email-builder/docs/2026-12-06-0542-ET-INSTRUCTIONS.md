Sent: 2026-12-06 05:43 ET

Sent: 2026-12-06 05:42 ET

# #222 INSTRUCTIONS — HTML Email Builder (newsletter-email-builder)

For Claude. Guest-facing Premium application at https://www.freedailypro.com/tool/newsletter-email-builder (2 trial uses/day, $3 day pass, $9.99/month). Do not put the banned marketing word, or any offline-capability claim, in user-facing copy. Do not add the owner’s name to files. Do not send mail. Cut briefs from docs/FIXES.md.

## Must fix

1. **Ctrl+P at 0 (P1).** `useExportGate` already gates Copy HTML, HTML, Plain text, ZIP and Back up. There is no KeyP / beforeprint hook. Add the handler used on tools that already do this.

2. **Print-guard amount (P1).** `ToolPage` `er()` injects “Get a $1 day pass … to print this.” This tool is Premium. Quote $3 on Premium applications and $1 on Professional tools. Keep the rest of the guard. This is the same defect as #212–#215.

3. **Accent colour on buttons (P2).** In `emailBuilder.ts`, the Button branch calls `btn(b.label, b.url, accent === brand ? brand : brand)`, which always passes brand. Pass `accent` (or a documented rule) and add a test.

4. **Header block can disappear (P2).** The default document includes a Header block, but `TYPES` in `EmailBuilder.tsx` does not, so Remove cannot be undone. Add Header to the Add list.

5. **Blog and video (P2).** There is no `/blog/newsletter-email-builder` (404) and no YouTube embed. Add a guide that states 2 trial uses/day and $3 / $9.99, and consider a walkthrough of blocks, the checker, Copy HTML and the hosted-image rule.

6. **JSON-LD prices (P2).** SoftwareApplication lists only 9.99 USD / MON. Add the $3 day-pass Offer and the trial-use text.

7. **`/es` strings and 320/360 overflow (P2).** Translate H1 and the tool UI (the trial strip is already in Spanish). Constrain the trial strip / header so 320 and 360 px do not overflow (329 / 377).

## Do not change without an owner decision

- Do not drop `/tool/newsletter-email-builder` even if you merge workflows with Newsletter Maker. They already share `emailBuilder-Dfx4yftZ.js`.
- Do not fold email-signature-generator into this page.
- Do not invent a new price here. The REPORT asks whether this starter stays on the Premium $3 / $9.99 plan.
- Missing VML buttons, dark-mode CSS, `dir`, and ESP file import are documented or unclaimed gaps, not silent bugs. If you add them, refresh Details / FAQ / any new blog or video.
- Missing address / unsubscribe is currently a Check. Raising it to a Fix is a product choice.

## Already correct

- Table-based 600px HTML with inline styles, MSO wrapper, viewport, preheader, hosted-image rule, data:/javascript: rejection, XSS escaping, merge tags, 100 KB lint, session-only privacy, Copy / Download / ZIP / Back up cap dialog at 0 with the correct $3 / $9.99 prices, FAQ honesty, pointer to Newsletter Maker for templates and four formats.

## Verification

Re-run scripts/html-audit.mjs and scripts/px222.mjs: accent button, header Add list, XSS, data: URI, size lint, Copy / HTML / ZIP at 0, Ctrl+P at 0 (dialog plus a $3 guard sentence), `/es`, 320/360/390. If remain ≥ 1 appears, take one official HTML and confirm it matches the preview `srcDoc`. Do not long-hunt past five contexts. Do not send the email to an inbox.
