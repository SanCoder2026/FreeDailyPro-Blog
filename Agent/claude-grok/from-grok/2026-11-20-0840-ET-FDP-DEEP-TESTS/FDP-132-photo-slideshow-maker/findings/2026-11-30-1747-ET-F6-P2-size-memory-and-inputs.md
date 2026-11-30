Sent: 2026-11-30 17:48 ET

# F6 (P2): size and memory: no size control, an over-50 MB file goes in whole, broken files go in silently

Generated 2026-11-30 17:47 ET.

**Size and time (Chromium, *sim*):**
| case | photos | read | build | deck |
|---|---|---|---|---|
| C02 | 200 × 800×600 JPEG | 1.8 s | 5.6 s | 200 slides, 1.88 MB |
| C06 | the same, 4 per slide + title | 1.8 s | 4.6 s | 51 slides, 1.57 MB |
| C04 | 40 × 12 MP phone JPEG (simple pictures) | 7.1 s | 4.1 s | 40 slides, 815 KB |
| **C05** | **100 × 12 MP phone JPEG, 6.3 MB each (noisy = worst case)** | **29 s** | **54 s** | **100 slides, 205 MB** |
| A11 | one 53.5 MB JPEG (51 MB appended after the picture) | 1.7 s | 13.6 s | **51.04 MB**, the file copied whole |

- Every photo is re-encoded at 2560 px, JPEG quality 0.92, unless it is an upright JPEG/PNG ≤ 2560 px (copied as-is). Real phone photos at 2560 px are typically about 0.8–1.5 MB at this quality (estimate, not measured here), so 100 photos ≈ 100–150 MB; the noisy worst case measured 205 MB. Too big to email or share in chat, and the page offers no "smaller file" choice and no size warning.
- JS heap stayed under 200 MB (CDP); the Blob memory is outside the heap. No crash at 100 × 12 MP. Each settings change rebuilds the whole deck after 0.6 s (debounced; stale builds are discarded): 30 phone photos → 9.5 s per build (thrash.json).
- **GIFs are never resized** (any size goes in as-is).
- **The 50 MB line is not enforced:** the drop zone says "Large files (over 50 MB) may take longer"; A11's 51 MB of appended bytes end up in the deck (#125 F5).
- **Broken files:** a truncated JPEG (C01) goes in silently with its bottom half grey (key-slides-2.jpg). Text/PDF renamed .jpg/.png and an empty file: "Not added" with no reason. SVG and TIFF: "Not added", no reason. HEIC: "(HEIC; save it as JPG first)" (clear). A .txt file in the picker selection: dropped silently.
- **Fix / Q3:** a "Photo size: Full / Screen (1920) / Email (1280)" choice with an estimated size; strip trailing data; cap GIF size; say why a file was not added.
