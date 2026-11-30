Sent: 2026-11-29 23:49 ET

Sent: 2026-11-29 23:49 ET

# INSTRUCTIONS: how this package was produced, and how to use it

- **Brief (Santosh, 11:19 PM ET):** deep-test #104 ocr-tool. Cover:
  - accuracy across scan types, multilingual text (CJK, Arabic RTL, Hindi, Spanish, German) and the picker vs the languages actually supported;
  - PDF input, Copy and downloads, large and corrupt files;
  - charging per result vs per load (and undercharging as on #103);
  - privacy first (image/text leaving the browser; third-party model downloads and their disclosure);
  - the C06 family for duplicates and merging, reusing #84–#86.
- **Work folder:** /workspace/deep/104-ocr-work (durable). It has a `.OWNER` marker, and no other agent wrote there. Large inputs are excluded from the zip and listed with sha256 in evidence/MANIFEST-excluded.json; regenerate them with scripts/make104.py and make104b.py.
- **Test data:** all synthetic and made up (names, codes, receipt). The handwriting cases are handwriting fonts, not real handwriting. Real handwriting will read worse, and the page already advises against it.
- **Constraints kept:** guest profiles only; stopped at the Quick Buy email field and at Stripe; no card; no ad clicks; no API/MCP testing; no site/repo changes; Stripe and OAuth params and UUIDs redacted.
- **Severity rules:** OWNER-DECISIONS.md. Per-page-load charging is P1; a full result at 0 uses is an owner question; copy and results count as uses.
- **Related correction:** #103's per-page-load finding was P2 and should be P1 under the same rule. That correction is in /workspace/deep/zips/FDP-103-webp-converter-2026-11-29-v2.zip.
- **How to read this package:** REPORT.md, then PRIORITIES.md. Use REPRODUCE.md for commands and findings/ for one page per issue. Evidence: evidence/json (raw runs), evidence/analysis (scores), evidence/cases (screenshots), evidence/matrix, evidence/page (HTML, text, JSON-LD, JS chunks), evidence/video, evidence/testfiles, evidence/downloads.
- **Caveats:**
  - Firefox and WebKit are Playwright builds.
  - Accuracy figures come from synthetic images; real photos vary.
  - The guest counter is sometimes pooled (Q2).
