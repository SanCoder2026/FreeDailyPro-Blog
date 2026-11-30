Sent: 2026-11-30 16:24 ET

# F3 (P2, privacy): the picture watermark keeps its EXIF/GPS and its full size

Generated 2026-11-30 16:23 ET. *sim* outputs.

## What happens
| case | picture | in the deck | kept |
|---|---|---|---|
| B01 | wm-logo.png (alpha) | ppt/media/watermark1.png, byte-identical | Artist SECRET-EXIF-ARTIST-130, Make SecretCam130, **GPS 40°44'55.68" N**, XMP Creator, description |
| B02 | wm-photo.jpg | ppt/media/watermark1.jpeg | Artist, camera, GPS |
| B03 | wm-big.jpg 6000×4000, 21.5 MB | ppt/media/watermark1.jpeg | the whole file: deck 38 KB → **21.5 MB**, no warning |

- `exiftool` on the extracted media shows the tags (analysis/ana-main.txt, wmExif).
- The FAQ says "The picture stays on your computer." The file does not go to the site (no POST), but its metadata goes to everyone who receives the deck.
- Deck metadata (author, last-modified-by, comments, keywords, notes) is kept too. The page does not promise to remove it and links Clean PowerPoint for Sharing as the next step, so that part is fine.

## Why
pptxWatermark writes the picture bytes as they are (magic-byte check only), with no re-encode and no size cap.

## Why it matters
Logos are often exported from phones or design tools with location and author tags. A watermark goes on decks that leave the company, so the photographer's GPS and name leave with it. A 21 MB deck bounces from many mail servers.

## Fix
- Re-encode the picture through a canvas (drops EXIF/XMP/GPS; keep PNG alpha), and downscale to about 2× the placed size (for example ≤ 2000 px long side).
- Say "Picture details such as location are removed" in the FAQ.
- Retest: test-cases T3.

Severity: P2 privacy (metadata the user did not see; no hidden slide content).
