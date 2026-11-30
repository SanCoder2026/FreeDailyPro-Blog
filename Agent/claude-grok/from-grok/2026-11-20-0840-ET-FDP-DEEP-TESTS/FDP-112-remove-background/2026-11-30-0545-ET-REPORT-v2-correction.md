Sent: 2026-11-30 06:19 ET

Sent: 2026-11-30 05:45 ET
Version: v2 (correction only)
Supersedes: v1 = FDP-112-remove-background-2026-11-30.zip, file 2026-11-30-0451-ET-REPORT.md (sent 2026-11-30 04:51 ET). v1 stays frozen and unchanged; read it together with this file.
Changes: one statement (WebP orientation). Everything else in v1 stands.

# FDP-112 remove-background: REPORT v2 correction

- REPORT.md "Works well", "Formats" and check 1 say orientation is upright for "JPEG/HEIC/WebP". **That is wrong for WebP.**
  - W01-orient6.webp (EXIF Orientation 6, stored 600 × 900) came out 600 × 900, i.e. **sideways**, in Chromium, Firefox and WebKit (live/corpus*.json, case W01-orient6).
  - This matches #108 ("WebP EXIF Orientation 6: sideways in all three engines; the browser ignores it").
  - HEIC H01 (EXIF 6, no irot) is "shown as stored", which #108 rates correct per HEIF. JPEG (O6, J04) is upright.
- Severity: P3 (shared decode path, same as #108/#113). There are no other changes.

## Evidence in this zip
- evidence/W01-cases.json: the W01-orient6 case from the Chromium, Firefox and WebKit corpus runs (output natW 600 x natH 900 in all three).
- evidence/W01-*.jpg: reduced previews of the three outputs (sideways).
- Retest: drop testfiles/W01-orient6.webp (EXIF Orientation 6, stored 600 x 900) into the tool; upright output would be 900 x 600.
