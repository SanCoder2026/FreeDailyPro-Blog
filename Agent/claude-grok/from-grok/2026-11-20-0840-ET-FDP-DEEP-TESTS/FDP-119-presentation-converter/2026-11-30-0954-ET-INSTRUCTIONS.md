Sent: 2026-11-30 09:54 ET

# How to use this package (FDP-119 Presentation Converter)

Generated 2026-11-30 09:54 ET.

1. Start with PRIORITIES.md (P0 first), then REPORT.md (22 checks, per-pair matrix), findings/F1–F11 and Q-owner-questions.md.
2. REPRODUCE.md has manual steps. test-cases.md has rerunnable cases and scripts/ holds the harness (see scripts/README.md).
3. Evidence:
   - evidence/results/<run>/: result.json, shots, srv answers (small ones) and preview PDFs.
   - evidence/analysis/: outputs.json/md, font, hidden-group and engine images, white/.
   - evidence/matrix, evidence/page (HTML + JS chunks), evidence/blog and evidence/testfiles.
   - Large files are listed in evidence/MANIFEST-excluded.json with a sha256.
4. "srv" means the exact server answer the Download button would give, minus the PDF badge. The trial pool was at 0 for most cases, so real Download rows are in RERUN-AFTER-RESET.md.

**Retest after a fix:** fresh guest profile, `GAP=20000 node scripts/px119-live.js scripts/cases-main.json retest`, then `python3 scripts/analyze119.py retest`.

**Interruption note:** the run was interrupted at about 09:50 ET on 2026-11-30, during px119-white.js (WebKit white-slide recheck; iPhone 13 S03 and all Pixel 7 grabs were missing).
- On resume, no other writer was active in the work folder: no harness process was running and no file changed over a 20 s check.
- Only the missing engines were rerun (`ONLY=iphone13,pixel7`). Completed live cases (main, extra, eng-*) were not redone.
- Findings F11, REPORT, REPRODUCE, test-cases, INSTRUCTIONS and scripts README were written after the resume.
