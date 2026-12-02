Sent: 2026-12-01 20:06 ET

# F6 — Reproduction across tools

- Hall typo `4.200` → 4.2 m, invalid-hall “180 of 1 (18000%)”, and `1e9` treated as not a valid hall: same engine and same live figures as #183 F1 and #180 F2.
- Unit dropdown does not convert: observed on this standalone page (not separately billed in #183).
- Rapid same-file CSV skip (12 clicks, 1 charge, ~0.2 s apart): same class as #185, #191, #192.
- Cap generic “mark from your PDFs and images” sentence: same dialog family as #190–#193; here it is factually right for PDF/PNG.
- Ctrl+P at 0 unmarked with page chrome: same class as #185–#193. This run had no near-blank shield page.
- Hero “Ads-free unlimited usage” and missing Professional chip: same as #190–#192 (#193’s Premium chip was present).
- Official PDF Helvetica WinAnsi drops CJK / Arabic / emoji: same as #192. This page’s PNG keeps those glyphs.
- Overflow 9 / 17, `/ar` 404, English locale H1, YouTube channel only: same as recent tools.
- Zero-as-invalid plus a misleading “of 1” area tile is the layout equivalent of #193’s falsy-zero grouping, but here `0` is correctly rejected as a hall size; the bug is the fallback tile, not a silent default dimension in the export (exports require a valid hall and at least one item).
