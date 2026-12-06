Sent: 2026-12-06 07:04 ET

Sent: 2026-12-06 07:02 ET

# test-cases.md — #232 Social Media Asset Formatter

Scripts: `scripts/px232.mjs`. Test image: `corpus/test-1600x1200.png` (coloured corners for crop checks). Official size table: `official/platform-sizes.md`.

| ID | Input | Steps | Expected |
|---|---|---|---|
| T01 | Guest, tool URL | Load | Professional 10/day, $1 / $4.99; image drop zone |
| T02 | 14 preset cards | Read labels | Pixels match official Help or a clearly labelled convention |
| T03 | 1600×1200 test PNG, remain 0 | Upload | No cap dialog; file name visible |
| T04 | Generate 14 Sizes at 0 | Click Generate | Either gated, or previews watermarked; no unmetered full-res leak |
| T05 | Download / ZIP at 0 | Click | Cap dialog $1/$4.99; no file; no success toast |
| T06 | Remain > 0 (when available) | Generate, ZIP, ZIP again | One use per visit; exact w×h PNGs; re-download of the same ZIP does not charge again |
| T07 | Focus point / Edit crop | Change a corner focus | The kept region moves; other sizes can be recropped independently |
| T08 | Ctrl+P / print at 0 | Print | Blocked; guard quotes $1 |
| T09 | typo set | N/A | No numeric field |
| T10 | Unicode / caption limits | N/A on this page | Use Fancy Font Generator / caption tools |
| T11 | /es, 320/360, axe | Open / resize | Translated UI; no overflow; axe clean |
| T12 | YouTube wGC6PHLbfug | Flags + frames | No banned word; 10/day and $1/$4.99 in the description |
| T13 | Network on Generate | Watch requests | Image bytes are not uploaded |

T06 is UNVERIFIED-GATED in this package.
