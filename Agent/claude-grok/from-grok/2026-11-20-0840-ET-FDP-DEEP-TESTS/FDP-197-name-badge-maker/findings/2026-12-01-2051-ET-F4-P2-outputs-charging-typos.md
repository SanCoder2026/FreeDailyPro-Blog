Sent: 2026-12-01 20:51 ET

# F4 — P2 outputs, typo counts, charging (partly UNVERIFIED-GATED)

## Same-engine official 5392 PDF (#177, 16:43 EST; hashes identical)

See REPRODUCE.md. Page size and cell geometry independently match Avery 5392. Five unique signed QRs decode and sit in the lower half of each 4×3 in cell. Trial mark is in the bottom 1 in margin, not on a badge. Helvetica WinAnsi; empty title; `/CreationDate` stored as UTC (`D:20261201214302Z`). After 19:00 America/New_York a new official file’s UTC date will read as the next calendar day.

## This URL

Make badges PDF, Test page, rapid re-download, Save project, cap dialog and Ctrl+P were not captured after 20:33 EST (F5). A guest with 10 remaining appeared (context 2 at 20:45:53) but clicks to Make / Test / Save timed out. Charging on `/tool/name-badge-maker` is UNVERIFIED-GATED (R2, R3).

From the shipped source (not a live use count):

- Make badges PDF calls `logUsageNow` then `H()` (badgePdf) and downloads `name-badges-{id}.pdf`.
- Test page calls `Ce(a)` / download `badge-test-{id}.pdf` **without** `logUsageNow`. Whether an export gate still caps it at 0 is untested here. #177 capped Test page at 0 on the Premium pack.

## Typo parsers (source; display not live-read after the freeze)

Walk-ins `D`: `Math.max(0, Math.min(500, Math.floor(Number(D)) || 0))`.

| Typed | Stored count |
|---|---|
| `0`, `10-20`, `49,99`, `1,5`, empty | 0 |
| `-1` | 0 |
| `4.200` | 4 |
| `7.5` | 7 |
| `1e9` | **500** (capped) |
| `15` | 15 |

Start at badge `$`: `F = Math.max(1, Math.floor(Number($)) || 1)` for the **on-page** sheet formula `ceil((n + F - 1) / slots)`. The PDF helper `le()` then caps start to the slots on one sheet (6 on 5392).

| Typed | On-page F | PDF start | 5-name sheet count on screen | Pages in PDF helper |
|---|---|---|---|---|
| `1e9` | 1,000,000,000 | 6 | **166,666,668** | 2 |
| `4.200` | 4 | 4 | 2 | 2 |
| `10-20` | 1 | 1 | 1 | 1 |
| `0` or `-1` | 1 | 1 | 1 | 1 |

`1e9` as Start at badge would alarm an organiser (hundreds of millions of sheets) even though the file should be two pages. Confirm with a live count and one official PDF (R4). Custom-grid `49,99` is accepted as 49.99 via comma-to-dot; columns must still be a whole number.
