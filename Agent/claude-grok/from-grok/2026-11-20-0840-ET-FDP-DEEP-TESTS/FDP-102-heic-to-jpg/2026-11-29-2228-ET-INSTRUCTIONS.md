Sent: 2026-11-29 22:28 ET

# FDP-102 package: how to use it

0. **File names:** every file starts with the send time `YYYY-MM-DD-HHMM-ET-` (box `date`, ET). Cross-references leave the prefix out.
1. **Read first:** REPORT.md (first line `Sent:`), then PRIORITIES.md, REPRODUCE.md, test-cases.md and findings/ (colour-and-bitdepth, formats-copy-batch, usage-privacy).
2. **Interruptions (why the dates differ):**
   - The run started 2026-11-22 and stalled (usage outage). Kept from then: the test files (make102.py) and the old page captures, only for comparison. The site had changed (all JS chunks renamed), so **every live result in this package was re-run on 2026-11-29**.
   - The 2026-11-29 session was cut again at ~22:22 ET, during the 0-use batch check. On resume, finished steps were not redone; only that check (zero-multi.json) was run, then the docs and the zip.
3. **Test data:** evidence/testfiles.
   - Synthetic (made up): S01–S10, X01–X07, built by scripts/make102.py; S05 carries made-up GPS 0.123456 N, 0.654321 E, Artist "Test Author", Model "iPhone 15 Pro (test)".
   - Real public samples (GPS and Artist removed with `exiftool -gps:all= -Artist=` before use): R01 iPhone 11 Pro and L01 (public iPhone HEIC samples), R02 iPhone 8, R03 libheif example image, R04 Sony a7 IV .HIF (public camera sample), R05–R07 Nokia HEIF conformance files (https://github.com/nokiatech/heif, see nokia-README). The download URLs of the iPhone and Sony samples were not recorded on 2026-11-22; they are public sample files, not anyone's private photos.
4. **Evidence:**
   - `outputs/`: what the tool produced (chromium `out-c`, formats `out-f`, Firefox `out-ff`, WebKit `out-wk`), identical to its downloads;
   - `downloads/`: real downloads (single, PNG, PDF with badge, batch WebP zip);
   - `analysis/`: compare-*.json, viz images;
   - `json/`: per-file corpus runs, download/zero, multi, picker, copy, counter state, privacy, links, quick buy, matrix;
   - `screens/`: JPG ≤1400 px; `html/`, `js/`: page and converter chunks; `blog/`, `video/`.
5. **Scripts:** see scripts/README.md.
6. **Rules:** guest only; no sign-in, payment, email or ad clicks; Stripe/OAuth IDs and the device id redacted; test data made up or public with location removed.
7. **Retest:** REPORT "After fixes, rerun". Converting one file costs no trial use; Download/Copy and batch Convert need a profile with uses left (the counter resets at midnight UTC, 7 PM ET).
