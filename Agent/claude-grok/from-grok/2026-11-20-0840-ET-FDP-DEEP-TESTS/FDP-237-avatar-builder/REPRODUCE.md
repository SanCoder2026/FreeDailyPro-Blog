Sent: 2026-12-06 07:36 ET

# REPRODUCE — #237 Avatar Builder

Sent: 2026-12-06 07:34 ET (America/New_York)

Guest / fresh profile only. Do not sign in, enter a card, or click ads.

## P1 — Preview at 0 exposes full output (FIXES #3)

1. Open https://www.freedailypro.com/tool/avatar-builder in a guest profile that is already at 0 remaining Premium uses (or after two earlier Premium downloads that day).
2. Confirm the strip shows 2 uses/day and 0 remaining, and that `usage.check` returns `tier: "premium"`, `limit: 2`, `allowed: false`.
3. Do not click Download PNG or SVG.
4. In DevTools, select the preview `<svg viewBox="0 0 200 200">`, copy the markup, and draw it to a 1024×1024 canvas (or run `scripts/px237.mjs`, which saves evidence/svg/preview-default-at0.svg and evidence/previews/preview-default-at0-1024.png).
5. Expected: the finished face is not available at full resolution until a use is taken.
6. Actual: the complete vector is in the page. The 1024 raster sha256 is `89c88058322659b7d4de5850ec69c11f30359346ca504836076bfc670e4e2fed`, identical to a simulated 1024 export of the same SVG.
7. Click Download PNG, then SVG: the cap dialog quotes $3 / $9.99 and 2 uses; no file is saved; no “Avatar downloaded” toast. evidence/download-png-at0.png.

## P1 — Cross-tool (a) and (b) (FIXES #1–#2)

1. On the same remain-0 page, inspect document style sheets for `@media print` (or run Playwright `page.pdf`).
2. Expected: print is blocked and the guard quotes a $3 day pass.
3. Actual: the guard text quotes $1. Snippet in analysis/print-guard-snippet.txt. PDF sha256 `7d7166896b84de175f03930f612f2281586c6a6aa5e4c80e13fde3a4c9dc4e9d`.
4. Ctrl+P was pressed while the Download cap dialog was open, so a dedicated Ctrl+P dialog was not isolated. Cite the consolidated list.

## P2 — Locales (FIXES #4)

1. Open https://www.freedailypro.com/es/tool/avatar-builder.
2. `document.documentElement.lang` is `es`, and some chrome (trial strip) is translated.
3. Title, H1, Download PNG, Randomize and the part labels remain English. evidence/locale-es.png.
4. `curl -I` /fr /de /pt /hi → 200; /ar → 404. hreflang is only en, es, x-default.

## P2 — JSON-LD and blog (FIXES #5)

1. View source, SoftwareApplication `offers.price` is `"9.99"` only (live/jsonld/block-2.json).
2. Open /blog/avatar-builder: part list and 2 trial usages a day are correct; $3 and $9.99 are absent.

## P2 — Mobile overflow (FIXES #6)

1. Resize to 320 and 360 CSS pixels.
2. `document.documentElement.scrollWidth` is 334 at 320 and 377 at 360; 390 is exact. evidence/mobile-320.png.

## P2 — YouTube (FIXES #7)

1. Video id `I4L9KC-9wZo` (youtube/video.mp4, 131 s).
2. Read youtube/video-flags.json and youtube/contact-sheet.jpg. Do not quote the title, title card, or end card.
3. Mid-video (e.g. youtube/frames/frame-03-56.30s.jpg) matches the current controls. JSON-LD VideoObject name differs; uploadDate 2026-09-23 matches.

## GATED checks (not reproduced live)

Same-file re-download and the trial badge on an official PNG/SVG were not run: all five hunt contexts opened at 0. `scripts/sim-export.mjs` still verifies pixel sizes and transparent corners from the captured SVG. `scripts/unit-avatar-export.mjs` covers `stripUiAttributes`, `applyCircleClip`, `buildAvatarSvg`, and `downloadSignature`.
