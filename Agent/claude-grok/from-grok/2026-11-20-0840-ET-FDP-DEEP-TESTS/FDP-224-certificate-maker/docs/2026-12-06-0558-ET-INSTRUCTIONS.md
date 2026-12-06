Sent: 2026-12-06 05:59 ET

Sent: 2026-12-06 05:58 ET

# #224 INSTRUCTIONS — Certificate Maker

For Claude. Guest-facing Professional tool at https://www.freedailypro.com/tool/certificate-maker (10 trial uses/day, $1 day pass, $4.99/month). Do not put the banned marketing word, or any offline-capability claim, in user-facing copy. Do not add the owner’s name to files. Cut briefs from docs/FIXES.md.

This page does not share the #211 book-cover canvas. It shares `badgeData` and `rowBatch` with #214 invitation-card-maker (hashes in analysis/hashes.json). The certificate PDF lives in `certificatePdf.ts`.

## Must fix

1. **Ctrl+P at 0 (P1).** `logUsageNow` already gates Download certificates; `downloadBlob` gates Save project. There is no KeyP / beforeprint hook. Add the handler used on tools that already do this. Keep the print-guard at $1 on Professional tools.

2. **First number hints (P2).** Wire `readHint` under the First number field. Exponent-style input (`1e9`) must be refused visibly, not applied as 0.

3. **Paper control (P2).** Add a Letter / A4 control on this page, or a clear control in ProjectBar, so visitors are not told “set in your project” with no way to set it here.

4. **Blog and video (P2).** There is no `/blog/certificate-maker` (404) and no YouTube embed. Add a guide that states 10 trial uses/day and $1 / $4.99, and consider a walkthrough of CSV import, preview, Letter/A4, and the two download shapes.

5. **JSON-LD prices (P2).** SoftwareApplication lists only 4.99 USD / MON. Add the $1 day-pass Offer and the trial-use text.

6. **`/es`, overflow, labels (P2).** Translate H1, title and tool strings. Constrain 320/360 overflow. Associate the signer Labels with their inputs (`htmlFor` / `aria-label`).

7. **Emoji note (P2).** In `pdfText.ts`, do not tell people to use a Word file on tools that do not offer one.

8. **Trial badge vs border (P2).** Lift or inset the badge so it stays inside the classic 24 pt frame (and a typical print margin) when a trial download is marked.

## Do not change without an owner decision

- Do not drop `/tool/certificate-maker` or fold it into invitation-card-maker, book-cover-maker, name-badge-maker or mail-merge-pdf. See the C36 table in the REPORT.
- Do not invent a new price here.
- Do not add a design-template gallery unless the owner asks; Details already disclose the limit.

## Already correct

- Live preview, 50-row CSV import, long-name fit, RTL/CJK picture-text notice, embedded FDPSans, exact Letter and A4 MediaBoxes, local logo/signature, XSS as literal text, Download and Save project cap dialog at 0 with $1 / $4.99, print-guard amount, FAQ honesty, privacy.

## Verification

Re-run scripts/px224.mjs: CSV 50, typo set + hints, Letter/A4 MediaBox, Ctrl+P at 0 (dialog plus the $1 guard sentence), `/es`, 320/360/390, axe on signer fields. If remain ≥ 1 appears, take one official PDF, confirm the trial badge sits inside the frame, click Download again for the same file (must not take a second use), and stop. Do not long-hunt past five contexts.
