Sent: 2026-12-06 07:29 ET

# PRIORITIES — #236 Mockup Generator

Sent: 2026-12-06 07:28 ET (America/New_York)

## P0

None.

## P1

1. Gate or watermark/downscale the preview canvas at 0 remaining. It is currently the full export bitmap (Browser 1200 px wide, Phone 600×1220, Tablet 900×1200). Keep Download gating and the no-toast-under-cap pattern, which already work. (FIXES #3)

2. Cross-tool (a): Ctrl+P at 0 — see `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md`. (FIXES #1)

## P2

3. Make very tall Browser previews usable (today they shrink to a sliver under `max-h-[500px]`). (FIXES #4)

4. Reject undecodable “.png” bytes the same way as a `.txt`. (FIXES #5)

5. Translate /es (and other live locales); complete hreflang; decide on /ar 404. (FIXES #6)

6. JSON-LD Offer and the blog should include $1 and 10 trial uses/day (blog already documents the frames and pixel sizes). (FIXES #7)

7. Fix 320/360 overflow. (FIXES #8)

8. Recut YouTube `eLgHCBuT9Pk` (flags in youtube/video-flags.json; align VideoObject name and uploadDate; state 10/day and $1 / $4.99). (FIXES #9)

## Enhancements (not defects)

- Do not merge with #232 or Book Cover Maker. The on-page “Next: Social Media Asset Formatter” handoff is enough.
- Photoreal scenes (Placeit-style) would be a different product.
- Item (b) already quotes $1 on this Professional page — no price change here.
