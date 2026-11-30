Sent: 2026-11-30 02:20 ET

# F3 (P1) The clean HEIC → JPEG copy can be saved at 0 trial uses

- Fresh guest showing "Trial: 10 uses/day · 0 remaining today" (10/10).
- Drop testfiles/H01-gps.heic. The tool converts it to JPEG **at drop time** and uses that full-size JPEG blob as the list preview `<img>`.
- The preview blob (137,443 bytes, sha256 b78f8941…) is **byte-identical** to the paid download `H01-gps-clean.jpg` from a charged run.
- Remove hidden data correctly opens the cap dialog and saves nothing, but right-click → "Save image as" on the preview saves the clean, metadata-free JPEG.
- Owner rule (Nov 21): a real way to save the file at 0 uses (e.g. "Save image as" on a byte-identical file) is P1.
- Fix: render a small canvas preview at drop; build the full clean JPEG only after the use is logged.
- Evidence: json/thumb-c.json, cases/THUMB-c-at-limit.
