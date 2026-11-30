Sent: 2026-11-29 22:28 ET

Sent: 2026-11-29 22:28 ET

# Formats, Copy and batches (P2 #3, #4, #5; P3 #6–#8)

- **Single file targets:** PDF, PNG, JPG. **Pre-drop picker and batch:** PDF, PNG, JPG, WebP, ICO, Base64 text, Text (OCR). Picking WebP before the drop is lost.
- **WebP in batch:** works (4 WebP in converted-files.zip, ICC kept, EXIF removed).
- **Copy:** JPG fails in Chromium and Firefox, works in WebKit; PNG works in Chromium and Firefox. Copy counts one use when it succeeds.
- **Broken input:** every X file is "detected as HEIC photo" and fails after ~32 s with the generic message; in a batch it's listed with "This conversion didn't work on this file." and left out of the zip without a note.
- **Alpha:** S09 PNG opaque. **Primary:** S10 → frame 1. **Sequence:** R06 fails. **.HIF:** refused. **Live Photo .MOV:** refused with a clear toast; still converts.
