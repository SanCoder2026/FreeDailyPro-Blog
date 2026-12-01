Sent: 2026-11-30 22:41 ET

# F7 · Map of the tool and what passed

Generated 2026-11-30 22:41 ET. Evidence: evidence/page/js/RepairPowerPoint.pretty.js, ana141.json, log.json.

## Engine (code)
1. Refuse empty / CFB (".ppt or password") / not a zip (searches the first 1 MB for a local header).
2. JSZip load; on failure, scan local headers one by one (deflate-raw) → "index was damaged … N readable parts were recovered one by one".
3. Every .xml/.rels part is checked by a small well-formedness checker; unreadable slides/notes are dropped and listed; an unreadable master/theme stops the repair.
4. Rebuild _rels/.rels, presentation.xml (+ rels) if missing/unusable (file-name order, sections/shows lost, said).
5. Per rels file: drop links to missing parts (pictures/charts/hyperlinks removed from the slide XML), duplicate ids.
6. presentation.xml: drop entries pointing at nothing; renumber duplicate/out-of-range slide ids (F1 bug: also hits section ids).
7. Re-attach slides to a layout, layouts to the master; rebuild master links.
8. Drop unreachable slides/notes/charts/media (pptxClean) and list them.
9. Rebuild [Content_Types].xml; consistency check (problemsLeft); output only if something changed.

## Passed
| check | result |
|---|---|
| Upload | none (max POST 10.8 KB AdSense ping; usage.log 126 B at Download only) ✓ |
| Privacy: orphan resurrection | orphan old slide (ORPHAN-OLD-SECRET) and orphan notes (ORPHAN-NOTES-SECRET) dropped, not re-listed ✓ |
| Truncated / no central directory | parts read one by one; C03 8/8 slides; C21 170/300 in 6 s ✓ |
| Bad CRC, data intact | kept ✓ |
| Damaged compressed slide | dropped and named ✓ |
| Missing [Content_Types].xml / presentation rels / presentation.xml | rebuilt and stated, incl. "Sections, custom shows and print settings were lost" ✓ |
| Broken layout link | re-attached to the first layout, stated ✓ |
| Duplicate / out-of-range ids | renumbered ✓ (section side: F1) |
| Missing picture | its place removed, stated per slide ✓ |
| Healthy, no sections | "Nothing was wrong … N slides", no file, not charged ✓ |
| Refusals | empty, random, password, .ppt, no master: clear message, not charged ✓ |
| Real = sim | 4/4 (Firefox) ✓; Firefox/WebKit reports equal Chromium's |
