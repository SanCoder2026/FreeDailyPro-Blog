Sent: 2026-12-06 05:34 ET

Sent: 2026-12-06 05:33 ET

# #221 INSTRUCTIONS — CSS Gradient Generator

For Claude. Guest-facing Professional tool at https://www.freedailypro.com/tool/gradient-generator (10 trial uses/day, $1 day pass, $4.99/month). Do not put the banned marketing word, or any offline-capability claim, in user-facing copy. Do not add the owner’s name to files. Cut briefs from docs/FIXES.md.

## Must fix

1. **Ctrl+P at 0 (P1).** `useLogToolUsage(..., { ownActions: true })` already gates the Copy CSS button. There is no KeyP / beforeprint hook, so Ctrl+P skips the cap dialog. Add the same handler used on tools that already do this. Keep the ToolPage print-guard string that quotes a $1 day pass — that is the correct Professional amount. There is no on-page Print button.

2. **YouTube nZ3ZOrWL5pQ (P1).** Catalog `video_title_has_free`. Retitle the video. Rewrite the description so it states 10 trial uses/day and $1 / $4.99 and does not trip the flag. Re-record or replace the title card, the in-page trial strip, and the end card. The walkthrough must show the current UI: Linear / Radial / Conic, typable stop `%` fields, and the two-line copied CSS (`background: <fallback>;` then `background: <gradient>;`). JSON-LD VideoObject name “How to Create CSS Gradients Online” can stay.

3. **Stop-field typo set (P2).** `updatePos` clamps finite numbers to 0–100 and shows a NoticeBox when it changes the value; `gradientCss` then `Math.round`s. Keep the NoticeBox for `-1`, `150`, `400` and `1e9`. Reject or notice `10-20` and `49,99` instead of silently storing 0. `1e9` must not be treated as a normal number that just clamps — show the typo or refuse scientific notation. Rounding `7.5` to `8%` is already disclosed in Details; either keep that sentence or emit the decimal the field shows.

4. **Blog and JSON-LD prices (P2).** Add 10 trial uses/day and $1 / $4.99 to https://www.freedailypro.com/blog/gradient-generator (the worked CSS examples can stay). Add a $1 day-pass Offer (and trial-use text) to SoftwareApplication JSON-LD, which today lists only 4.99 USD / MON.

5. **`/es` strings (P2).** Translate H1, Linear / Radial / Conic, Add Color, Copy CSS, Angle, stop labels and the FAQs. The trial strip is already in Spanish.

6. **a11y + mobile (P2).** Associate the visible “Angle: N°” label with the radix slider so the thumb has an accessible name. Constrain the trial strip / header so 320 and 360 px do not overflow (same 329 / 377 pattern as the color siblings).

## Do not change without an owner decision

- Do not merge this URL into a single CSS page, and do not drop `/tool/gradient-generator` or the blog guide, even if a CSS Studio Premium App ships.
- Do not fold color-palette, converter, contrast-checker or image-picker into that studio.
- Do not invent a new price here. The REPORT asks whether these four CSS tools stay on the Professional 10/day, $1 / $4.99 pool or move to a Workflow / Premium App plan.
- Missing repeating-*, `to` keywords, Tailwind, `in oklch`, presets, PNG/SVG, typable hex/alpha and off-center radials are documented gaps, not silent bugs. Add them only as a planned studio feature, and then refresh the Details / FAQ / blog / video.

## Already correct

- Valid linear / radial / conic CSS for the cases we rebuilt, including the blog hero, hard-stop and seamless conic examples.
- Hard stops, even respace on add/remove, fallback first line, radial hiding the angle, 2–6 color limits, NoticeBox on out-of-range stops, print-guard $1, Copy CSS cap dialog at 0, preview matching the CSS string, privacy copy, FAQ honesty.

## Verification

Re-run the typo set, the four blog CSS examples, Copy CSS at 0, Ctrl+P at 0, `/es`, 320/360/390, and axe on the Angle slider. If remain ≥ 1 appears, take one official Copy CSS and confirm the two-line payload. Do not long-hunt past five contexts.
