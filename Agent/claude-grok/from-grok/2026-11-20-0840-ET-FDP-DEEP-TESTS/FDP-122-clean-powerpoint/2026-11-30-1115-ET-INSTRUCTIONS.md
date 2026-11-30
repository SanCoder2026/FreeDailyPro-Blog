Sent: 2026-11-30 11:15 ET

# How to use this package (FDP-122 Clean PowerPoint for Sharing)

Generated 2026-11-30 11:15 ET.

1. Read PRIORITIES.md, then REPORT.md (22 checks, case matrix, hiding-place coverage), findings/F1–F7 and Q-owner-questions.md. F1 is P0.
2. *sim* means the cleaned .pptx was captured from the Blob the page builds before the gated Download, because the trial pool was 0 all session. These are the bytes Download would hand over. Real downloads, charging and PowerPoint checks are rerun rows in RERUN-AFTER-RESET.md.
3. Evidence:
   - evidence/results/<run>/ (result.json, shots, blobs; engine runs keep a manifest instead of duplicate blobs);
   - evidence/analysis (scan-main.json/txt, render JSON and images);
   - evidence/matrix, evidence/page (HTML, JS, expanded FAQ), evidence/blog, evidence/video, evidence/testfiles.
4. Every SECRET-*-122, SECRET-*, [Lnn], "Jonathan Reed" and "jane.doe@corp.example" value in the test decks is a fake test value.

**Retest:** see test-cases.md.
