Sent: 2026-11-30 04:22 ET

# F7 (P2, verified live): HEIC/TIFF/SVG fail with a misleading message
- HEIC (H01 iPhone-style, H02 plain, H04 grey ramp), TIFF (T01) and SVG input (S01, V20) → "Couldn't convert that image. Try a different file, or a smaller/simpler image." in all engines. Text renamed .jpg, zero bytes and random bytes give the same message.
- The FAQ lists "JPG, PNG, and WebP", but the sibling Image Tools (Convert, Compress, Splitter) decode HEIC/TIFF with shared decoders.
- 1×1 px input → an empty SVG (144 B, no paths), no message. GIF → first frame, no message. Truncated JPEG accepted silently.
- Fix: use the shared HEIC/TIFF decoders; format-specific messages; warn on empty results.
