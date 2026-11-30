Sent: 2026-11-30 15:47 ET

# F4 (P2, accessibility): no contrast check on the palette; an unreadable theme is accepted silently

Generated 2026-11-30 15:47 ET. *sim* outputs; contrast computed with the WCAG 2.x formula in scripts/ana129.py.

## What happens
- **No warning, no contrast hint.** The twelve colours can be set to anything, and nothing on the page mentions contrast (side.json logoEtc.contrastWarn false).
- **A09:** Text (dark 1) F5F5F5 on Background (light 1) FFFFFF = **1.09:1**; Accent 1 FFFF66 on white = **1.06:1**. The result says "2 colours changed. 4 slides kept." New title and body text and the accent shape are practically invisible (analysis/apply-cases.jpg, top row).
- **Defaults and picker cases:**
  - accent1 FF0066 on white = 3.86:1 (A08), below 4.5:1 for text;
  - the Office 2007 accents kept in T01 (9BBB59, 4BACC6, F79646) are 2.2–2.6:1 on white, and accent2 F97316 is 2.8:1, and are offered without comment;
  - white text on accent 1 (the default for filled shapes) is not checked either.
- **Picker labels.** The colour pickers are labelled "Pick Accent 1" etc. Hex boxes are 96×32 px and pickers 40×36 px: below 44 px tap targets on phones.

## Fix
- **Show a contrast badge** next to each pair that PowerPoint actually uses:
  - dk1/lt1 and dk2/lt2: text on background;
  - lt1 on each accent: white text on filled shapes;
  - each accent and hlink on lt1: charts, links.
  - Badge levels: AA ≥ 4.5, large-text 3.0, fail.
- **Warn before the build** when dk1/lt1 is under 4.5:1.
- **Offer a one-click "make readable"** that darkens or lightens the failing colour.
- Retest: test-cases T4.
