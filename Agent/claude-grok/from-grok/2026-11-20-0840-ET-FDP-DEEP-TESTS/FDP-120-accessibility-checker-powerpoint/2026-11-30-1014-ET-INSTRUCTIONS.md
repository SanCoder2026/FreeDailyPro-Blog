Sent: 2026-11-30 10:14 ET

# How to use this package (FDP-120 PowerPoint Accessibility Checker)

Generated 2026-11-30 10:14 ET.

1. Read PRIORITIES.md, then REPORT.md (22 checks, precision/recall), findings/F1–F7 and Q-owner-questions.md.
2. The ground truth is evidence/testfiles/ground-truth.json, with the decks made by scripts/make120.py. The scores are in evidence/analysis/score.md.
3. *sim* means the report CSV and corrected .pptx were captured from the page's Blob, because the trial pool was 0 all session. They are the bytes the Download buttons would give. Real Downloads and charging are rerun rows in RERUN-AFTER-RESET.md.
4. Evidence:
   - evidence/results/<run>/ (result.json, shots, blobs);
   - evidence/analysis (score, fixdiff, thumbnails);
   - evidence/matrix, evidence/page (HTML, JS chunks, expanded FAQ), evidence/blog, evidence/testfiles.

**Retest:** see test-cases.md. Pace is not an issue: .pptx checks run in the browser, with no server rate limit.

**Housekeeping in this run:** RERUN-AFTER-RESET.md got live charging recheck rows for #114–#118. Each says the sent F3 came from code only, #119 did not reproduce it live, and a -vN correction follows if needed.
