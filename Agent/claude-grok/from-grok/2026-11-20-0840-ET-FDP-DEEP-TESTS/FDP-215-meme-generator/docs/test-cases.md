Sent: 2026-12-06 04:38 ET

Sent: 2026-12-06 04:37 ET (America/New_York)

# FDP-215 test cases — Meme Generator

Reusable cases for a fix pass. IDs are stable.

| ID | Input / setup | Steps | Expected |
|---|---|---|---|
| TC-01 | Fresh guest, desktop | Open `/tool/meme-generator` | 200, H1 Meme Generator, strip 2 uses/day, $3 / $9.99, drop zone, no template picker |
| TC-02 | `corpus/photo-800x600.png` | Drop onto the zone | Canvas at 800×600; default TOP TEXT / BOTTOM TEXT outlined and centred |
| TC-03 | Top `你好 🎉 … LONG …`, bottom `عالم bottom line` | Type into the two text boxes | Inputs keep mixed script; canvas shows capitals for Latin, keeps CJK / emoji / Arabic, wraps to at most 3 lines |
| TC-04 | Empty top, only bottom | Clear the top box | Only the bottom caption is drawn |
| TC-05 | Tiny GIF | Drop `corpus/tiny.gif` | A still frame on the canvas; download would still be a PNG (FAQ) |
| TC-06 | Remain 0, Download Meme | Click Download Meme | Cap, $3 / $9.99, no file, no usage.log |
| TC-07 | Remain 0, Ctrl+P | Print | Cap dialog (today: missing) and print-guard must quote $3 (today: $1) |
| TC-08 | Remain ≥ 1, official PNG | Download Meme | `meme.png` at source W×H; trial badge in reserved corners, not on the captions |
| TC-09 | Remain ≥ 1, same-file re-download | Download again in the same visit | Must not take a second use |
| TC-10 | Privacy | Drop a photo, type captions, watch POSTs | No image bytes or caption text in network POSTs. Google Fonts may load Anton |
| TC-11 | Numeric typo set | Look for a font-size field | Today: no such field (N/A). If one is added, apply `4.200`, `1e9`, `10-20`, `49,99`, `-1`, `7.5` |
| TC-12 | Locales `/es`, `/fr` | Open locale URLs | 200, `html lang` set; after a localization pass, H1 and UI should not stay English-only |
| TC-13 | Mobile 320 / 360 / 390 | Open, drop a photo | No meaningful overflow (today: 37 px at 320). No text-box drag to touch-test |
| TC-14 | axe wcag2a/aa | Desktop and 390 | Desktop already 0; fix the 390 contrast node |
| TC-15 | YouTube `iWPx1v6eR_Y` | Read title and description | 2 uses/day and $3 / $9.99; title and description must not use the banned marketing word |
| TC-16 | Old C15 URL | Open `/tool/meme-video-generator` | Should 301 to add-text-to-video (today: 404) |

Scripts: `scripts/px215.js`, `scripts/layout-test.mjs`. Corpus images in `corpus/`.
