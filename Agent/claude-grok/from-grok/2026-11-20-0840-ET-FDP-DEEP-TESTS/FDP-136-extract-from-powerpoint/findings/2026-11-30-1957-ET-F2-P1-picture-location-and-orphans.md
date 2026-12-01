Sent: 2026-11-30 19:57 ET

# F2 (P1, privacy): extracted pictures keep GPS and camera details; deleted pictures ship as "design" pictures

**Evidence (A01, *sim* ZIPs; exiftool in analysis/ana136.json):**
- `slide03_image1.jpg`, `slide03_image2.png`, `slide03_image3.jpg`: **GPS 48°51'30" N 2°17'40" E**, Make SECRET-MAKE-125, Model, **Artist**, **ImageDescription**, and a PNG **Comment**. They are copied byte for byte (ZIP STORE), on purpose ("no re-compression").
- The page explains cropping ("you get the full, uncropped picture"; `slide03_image4.png` is 800×400 while the slide shows half). That disclosure is good. It says **nothing about location or camera data**. Shared with #125 / #132 / #134 F1.
- `template_image99.png` is a picture that is in ppt/media but used by **no** slide, layout or master (a deleted picture PowerPoint kept). With "Include pictures from the slide design" ticked it comes out as a "design" picture, with GPS. The page says design pictures "belong to the slide layouts or the master".

**Fix:** keep the originals, but say so before Extract: "3 pictures carry a location (GPS) and camera details", with a tick "Remove location and camera details" (strip EXIF/XMP/PNG text chunks without re-encoding pixels), and default it on. List unused pictures as "not used anywhere in the deck (deleted)", left out unless ticked separately.
**Retest:** A01 → the note shows the GPS count; with the tick, exiftool finds no GPS/Make/Artist/Comment and the pixels are unchanged; image99 appears only under "unused".
