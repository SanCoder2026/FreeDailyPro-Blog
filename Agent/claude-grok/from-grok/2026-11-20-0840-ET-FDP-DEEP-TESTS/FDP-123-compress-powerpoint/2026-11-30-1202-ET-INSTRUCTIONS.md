Sent: 2026-11-30 12:02 ET

# How to use this package (FDP-123 Compress PowerPoint)

Generated 2026-11-30 12:02 ET.

1. Read PRIORITIES.md, then REPORT.md (22 checks, case matrix), findings/F1–F9 and Q-owner-questions.md. There is no P0; F1 is P1.
2. *sim* means each level's .pptx was captured from the Blob the page builds before the gated Download, because the trial pool was 0 all session. These are the bytes Download would hand over. Real downloads, charging and PowerPoint checks are rerun rows in RERUN-AFTER-RESET.md.
3. The "PowerPoint-rule reference" in F5 is a *simulation* (scripts/ref123.py), not real PowerPoint.
4. Evidence:
   - evidence/results/<run>/ (result.json, shots, blobs: main and extra keep Default/Strong plus a few others; the rest are listed with size and sha256 in MANIFEST-excluded.json);
   - evidence/analysis (ana-*.json, quality-table.md, baselines.json, render.json and page images);
   - evidence/matrix, evidence/page (HTML, JS, expanded FAQ), evidence/blog, evidence/video, evidence/testfiles.
5. Every SECRET-*-123 value is fake. Photos are synthetic or box wallpapers.

**Retest:** see test-cases.md.
