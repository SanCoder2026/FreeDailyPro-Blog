Sent: 2026-11-30 23:57 ET

# F3 · P2 · Large decks: time and size

Generated 2026-11-30 23:57 ET. Evidence: evidence/results/A/log.json (`splitMs`), evidence/results/A3 (B01EACH), evidence/analysis/ana143.json (bytes per part), MANIFEST-excluded.json (large ZIPs).

| deck | split | parts | time | output |
|---|---|---|---|---|
| O1 8 slides 58.8 KB | one per slide | 8 | 1.5 s | ZIP 277 KB |
| L1 20 slides 1.37 MB (one 1.4 MB picture on every slide) | every 5 | 4 | 1.1 s | 4 × 1.41 MB, ZIP 5.6 MB (shared picture in each, disclosed in the FAQ) |
| B01 300 slides 621 KB | every 10 | 30 | 57 s | ZIP 1.5 MB |
| B01 300 slides 621 KB | one per slide | 300 | **532 s (8.9 min)** | **ZIP 9.6 MB** (15× the deck), 31–34 KB per part, all valid |

- The engine calls the full "keep these slides" routine once per part, and each call re-reads and re-cleans the whole deck. 30 parts take 57 s, but 300 parts take 532 s (time grows with parts × deck size).
- There is a Stop button and "File N / 300" progress.
- Embedded fonts: S1's embedded Georgia (25 KB, used on slide 1 only) is copied into all 8 one-slide parts.

**Fix:**
- Read the deck once and build every part from that.
- Keep embedded fonts only in parts that use them.
- Show an estimate ("about 9 MB, a few minutes") before splitting a large deck into one file per slide.
