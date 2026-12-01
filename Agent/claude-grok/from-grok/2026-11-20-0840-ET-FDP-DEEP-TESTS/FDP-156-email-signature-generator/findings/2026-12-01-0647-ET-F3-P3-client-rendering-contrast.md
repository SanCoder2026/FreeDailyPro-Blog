Sent: 2026-12-01 06:47 ET

# F3 (P3): e-mail client rendering: dark mode, contrast, narrow width · 2026-12-01 06:47 ET

S-render (Chromium, no web fonts, `analysis/render-sheet.png`):

| item | light (#fff) | dark (#1f1f1f, client without inversion) |
|---|---|---|
| name #111111 | 18.88:1 | **1.15:1** |
| title/company #555555 | 7.46:1 | **2.21:1** |
| links (accent #2563eb) | 5.17:1 | **3.19:1** |
| address #777777 | **4.48:1** | 3.68:1 |

- A long unbreakable e-mail/website makes the table 523 px wide at 320 px (other cases fit at 304 px).
- Structure is sound: one table, inline styles, Arial, `alt` on the logo (company or name), width 80; 0 html5lib errors. html-validate flags only style rules (inline styles, missing tbody) that are normal for e-mail.

**Fix:** address grey #767676 or darker; allow wrapping on the contact line; add a one-line dark-mode tip under the preview (the blog already has it); optionally a "dark-mode safe" colour preset.
