Sent: 2026-12-01 18:20 ET

# F5 — P3 locales, overflow, YouTube

**Result:** reproduced, same pattern as #175–#183.

- `/ar/tool/giveaway-branding-manager` 404.
- `/es` `/fr` `/de` `/pt` `/ja` `/zh` 200, English title "Prize Draw & Event Merchandise Manager - Fair Draw | FreeDailyPro."
- Overflow: 320 CSS px → 9 px; 360 CSS px → 17 px.
- YouTube: channel only. No VideoObject.
- CJK / Arabic names were accepted in the draw box (12 entries / 14 tickets) but were not printed on an official file or a completed draw (gated). After reload those names were gone, so Ctrl+P did not include them.
