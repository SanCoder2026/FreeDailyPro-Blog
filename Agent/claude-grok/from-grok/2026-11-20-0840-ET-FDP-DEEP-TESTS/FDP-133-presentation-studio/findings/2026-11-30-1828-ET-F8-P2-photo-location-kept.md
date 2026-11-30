Sent: 2026-11-30 18:28 ET

# F8 (P2; see Q1): photo location and camera data stay in the "finished" deck unless compression happens to re-save the picture

Generated 2026-11-30 18:28 ET. exiftool on ppt/media of each *sim* output.

| case | steps | GPS / camera / artist in output |
|---|---|---|
| B03, B04 | Print, Accessibility-first recipes | kept (K01 image1.jpg) |
| B05 | every Clean option ("Author details" ticked) | **kept** |
| D03 | numbers + watermark | kept in 2 pictures |
| E01 | Strong on a 30 MB photo deck | removed from the picture it re-saved; **kept in image7.jpg** (the portrait phone photo #123 F1 never compresses) |
| B01, B02, E03, C02 | compression re-saved every picture | removed |

- Nothing on the page or in the report mentions photo location. "Author details" in Clean for sharing sounds as if it covers who took the photos and where.
- Same behaviour as Compress PowerPoint (#123 F4, P2) and Clean PowerPoint; filed P2 for consistency, with Q1.

## Fix
Add "Photo location and camera details" to Clean for sharing (lossless: drop the APP1/XMP segments without re-encoding), on in Email-ready; list it in the report ("Removed location from 3 photos").
