Sent: 2026-11-30 10:40 ET

# How to use this package (FDP-121 Add Slide Numbers to PowerPoint)

Generated 2026-11-30 10:40 ET.

1. Read PRIORITIES.md, then REPORT.md (22 checks, case matrix), findings/F1–F9 and Q-owner-questions.md.
2. *sim* means the output .pptx was captured from the Blob the page builds before the gated Download, because the trial pool was 0 all session. These are the bytes the Download button would hand over. Real downloads and charging are rerun rows in RERUN-AFTER-RESET.md.
3. Evidence:
   - evidence/results/<run>/ (result.json, shots, blobs);
   - evidence/analysis (inspect, render JSON and PNG crops);
   - evidence/matrix, evidence/page (HTML, JS, expanded FAQ), evidence/blog, evidence/video, evidence/testfiles.
4. The canary strings in the test decks (SECRET-*-121) are fake test values.

**Retest:** see test-cases.md. Load a fresh page per case, because options persist across files on one page.
