Sent: 2026-11-30 20:58 ET

# F4 · P2 · Bloat (no image dedupe, identical designs kept twice) and sections flattened

Generated 2026-11-30 20:57 ET. Sizes in KB = 1024 bytes, as the page shows them. Code: pptxEdit `J()` copies each later deck's parts under new names. It does no content hashing.

## Measurements (ana138.json)
| case | slides | masters / layouts | media (duplicates) | size |
|---|---|---|---|---|
| m-ab (D1+D2, both use shared.png) | 9 | 2 / 22 | 3 (1) | 79.9 KB |
| m-aa (D1+D1) | 8 | 2 / 22 | 2 (1) | 78.4 KB |
| m-ac (D1+D3, same design) | 8 | 2 / 22 | 2 (1) | 78.3 KB |
| m-ac-first (same, "Use the first deck's design") | 8 | **1 / 11** | 2 (1) | **57.6 KB** |
| m-eleven (10 × D3 kept) | 40 | **10 / 110** | 10 (**9**) | 337 KB |
| m-big (3 × B01, 300 slides each) | 900 | 3 / 33 | 153 (**102**) | 1.81 MB |

- The same picture is stored once per deck. A logo used in 10 decks is stored 10 times.
- Decks with an identical master (byte-identical theme/master/layouts) are still kept as separate designs unless the user ticks "Use the first deck's design". The after-note says "Each file keeps its own design, so the merged file has 10 slide masters" even when all 10 are the same.
- "Use the first deck's design" is refused when one layout name differs: D2 → 'uses a layout called "beta special" that the first file does not have'. There is no way to map that one layout.

## Sections
- With sections in the first deck: kept. Each later deck becomes **one** section named after its file, and **its own sections are lost** (D2 "Beta part A/B" → "D2-beta").
- With no sections in the first deck: **no sections at all**, even though section-per-file is the most useful outline of a merged deck (m-big, m-eleven).

## Other structure (PASS)
Order exact; no duplicate slide/master/layout IDs; IDs above 2147483648; no dangling rels; no orphans; content types complete (editable). 13–19 empty folder entries in the zip (P3).

## Fix
- Hash media (and embedded fonts/workbooks) and store each once.
- Detect identical masters/themes and merge them automatically.
- Keep each deck's sections, nested under or prefixed with the file name. Offer "one section per file" even when the first deck has none.
- Let the user map an unmatched layout to the closest one.
