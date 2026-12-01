Sent: 2026-11-30 22:41 ET

# F1 · P1 · Healthy decks with sections are "repaired", miscounted ×2, and their sections are broken (charged)

Generated 2026-11-30 22:41 ET. Evidence: evidence/results/A-chromium/blobs/H1.dom.txt, case-H1.png; evidence/results/B-firefox/out/H1-H1-healthy-repaired.pptx (real); evidence/analysis/ana141.json (`sldIds`, `sectionIds`, `sectionDangling`); evidence/page/js/RepairPowerPoint.pretty.js lines 599–618, 760–761.

## Seen
- Input H1: a healthy 8-slide deck with 3 sections (`<p14:sectionLst>` with `<p14:sldId id="256">…263`, exactly as PowerPoint writes it). python-pptx and LibreOffice open it.
- Page: "**Repaired file: 16 slides kept.**" Fixed: 8× "A slide id was duplicated or out of range and was renumbered." Preview: "Slide 1 of 8". "Download the repaired file" (Firefox real download: **charged**, 7 → 6 remaining).
- Output: real slide ids 256–263 unchanged; **section ids rewritten to 264–271, none of which is a slide** (8/8 dangling). PowerPoint uses these ids to place slides in sections. Expect the sections to be emptied or a repair prompt (desktop PowerPoint not available → rerun row).
- Same in every output from a section deck (C02a, C03, C04, C05a, C08, C09a/b, C11, C11b, C20, W1–W4), and the count is doubled in the damaged ones too: C01 "11 slides kept" (3 real), C02b/C06/C07/C10/C19 "15" (7 real). C08's real duplicate ids are fixed, and the section list still points at the old ids.
- Decks without sections (H2, H3) correctly get "Nothing was wrong … 3 slides / 300 slides", no file, no charge.

## Cause (code)
`/<(?:\w+:)?sldId\b…/` matches both `<p:sldId>` and the section list's `<p14:sldId>`. The renumber pass treats the section copies as duplicates, and the slide count (`match(/<(?:\w+:)?sldId\b/g).length`) counts both.

## Why it matters
It is the Repair PDF problem in reverse: no damage is reported as damage, the slide count is wrong, a healthy file is altered, and the user pays for it.

## Fix
Only touch `<p:sldId>` inside `<p:sldIdLst>`. When a real id is renumbered, apply the same mapping to `p14:sldId` in the section list, and drop section entries whose slide was removed. Count slides from `p:sldIdLst` only. Add a regression test with a sectioned deck (Q1).
