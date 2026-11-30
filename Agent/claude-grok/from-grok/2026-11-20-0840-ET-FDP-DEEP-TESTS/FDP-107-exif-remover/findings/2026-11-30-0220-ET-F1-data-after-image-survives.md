Sent: 2026-11-30 02:20 ET

# F1 (P0) Identifying data outside the standard JPEG sections survives while the page says "Clean"

**What the page promises:** "removes it", the result line "Clean: … (removed: GPS location …)" or "No hidden data found", and "After cleaning, the tool reads each result again to confirm no location or camera data is left."

**What the code does:** `fe()` walks JPEG segments only up to the first SOS, removes APP1/APP3–13/APP15/COM, keeps APP0 (incl. JFXX) and APP2 (incl. MPF), and then appends `e.subarray(scanStart)`, which is **everything to the end of the file**, including data after the end-of-image marker. The self-check `F()` re-parses with the same limited parser, so it can't see what was left.

**Live results (Chromium; Firefox identical bytes):**
| File | Survives in the "clean" copy | Page said |
|---|---|---|
| J05 MPF second image (camera "large preview" layout) | second JPEG with GPS 40.6892/-74.0445, OwnerName, SerialNumber; ExifTool reports 7 GPS tags | Clean (removed: GPS location) |
| J06 Samsung SEFT trailer | Samsung TimeStamp (capture time), MCCData "United States", EmbeddedImage = uncropped original with GPS/owner/serial | Clean (removed: GPS location, camera or phone model) |
| J07 motion-photo layout | MP4 with Keys:Location +40.6892-074.0445/ and a comment | Clean (removed: GPS location, XMP data) |
| J08 APP0 JFXX thumbnail | 120×80 thumbnail of the **uncropped** picture (shows "HOUSE 42 SECRET") | No hidden data found |
| J10 FotoStation, J11 AFCP (real ExifTool samples) | IPTC By-line, City, Caption, Keywords, crop data | No hidden data found |
| X09 text after the image | "Ola Testperson 40.6892,-74.0445 SECRET-TRAILER" | Clean |

**Realism:** the MPF, Samsung, motion-photo and JFXX files are replicas built to the documented layouts (ExifTool decodes them as MPImage2, Samsung trailer, motion video and JFXX). Samsung trailers and motion photos are written by default by many current phones. What they hold varies by model, so this test can't say which real phones leak GPS. It does show that **whatever is there passes through untouched and is called Clean**. FotoStation/AFCP are real-world sample files.

**Steps:** drop testfiles/J06-samsung-trailer.jpg → Remove hidden data → `exiftool -a -G1 -ee J06-samsung-trailer-clean.jpg` → Samsung tags; `exiftool -b -EmbeddedImage … | exiftool -GPS* -` → GPS.

**Fix:** cut the output at the primary image's EOI; drop JFXX and MPF; fail the self-check if any bytes follow EOI or an unknown APP segment remains; explain on the page what is removed and that motion-photo video is removed too.
