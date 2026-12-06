Sent: 2026-12-06 07:36 ET

# test-cases — #237 Avatar Builder

Sent: 2026-12-06 07:34 ET (America/New_York)

Reusable cases. Guest only. Scripts: `scripts/px237.mjs` (live Playwright), `scripts/unit-avatar-export.mjs`, `scripts/sim-export.mjs`.

| ID | Input | Steps | Expected |
|---|---|---|---|
| T01 | Fresh remain 0 | Load the tool, read strip + `usage.check` | Premium, limit 2, remain 0, $3 / $9.99 on the strip |
| T02 | Default face at 0 | Serialize preview SVG; rasterize at 1024 | (Defect) Full vector source is present; 1024 raster matches a simulated export |
| T03 | Randomize | Click Randomize several times | Look changes; Size, Circle crop, Transparent background stay put |
| T04 | Download PNG at 0 | Click Download PNG | Cap dialog $3 / $9.99, 2 uses; no file; no “Avatar downloaded” toast |
| T05 | Download SVG at 0 | Click SVG | Same cap; no file; no toast |
| T06 | Ctrl+P / print CSS at 0 | `page.pdf` + Ctrl+P | Cross-tool (a); guard must quote $3 (item (b) currently quotes $1) |
| T07 | Day Pass button | Open cap, click Buy Day Pass, stop at email | Email prompt for a $3 pass; do not enter email or a card |
| T08 | Size select | Change 256 / 512 / 1024 | Only those three values; typo set N/A |
| T09 | Circle + transparent | Simulate export of captured SVG (or download on a remaining use) | Corners alpha 0; SVG width/height follow Size; transparent SVG has no background rect and, with circle, a clipPath |
| T10 | Face × hair grid | Click round/oval/square × short/bald/bun/long/spiky | Hair sits on each shape; no overflow out of the 200 viewBox |
| T11 | Network during build | Change parts at 0 | No image POST; only auth / usage / funnel / insight |
| T12 | /es, /fr, /de, /pt, /hi, /ar | Open each locale | /es `lang=es` and translated chrome; core UI still English (defect). /ar 404 |
| T13 | 320 / 360 / 390 | Resize, axe at 390 | No overflow (currently 334 / 377 / 390); axe 0 serious |
| T14 | Blog + JSON-LD | Read Offer and /blog/avatar-builder | 2/day and $3 / $9.99 (Offer currently monthly only; blog omits prices) |
| T15 | YouTube `I4L9KC-9wZo` | yt-dlp, flags, frames | Mid-video matches; no banned-word flags (currently flagged) |
| T16 | Remaining use (when one is available) | Download PNG, re-download same file, then change Size and download again | First download takes one use and badges the file; identical re-download is unmetered; a new size takes another use or opens the cap |
| T17 | axe desktop | axe-core wcag2a/2aa/21aa | 0 serious / critical (passed this run) |
