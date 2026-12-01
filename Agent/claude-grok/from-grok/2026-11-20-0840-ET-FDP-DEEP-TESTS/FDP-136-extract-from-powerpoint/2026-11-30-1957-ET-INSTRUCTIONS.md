Sent: 2026-11-30 19:57 ET

# How to use this package (FDP-136 Extract From PowerPoint / extract-from-powerpoint)

Generated 2026-11-30 19:57 ET.

1. **Reading order:** PRIORITIES.md, then **findings/F1 (P0, privacy)**, F2 (P1, picture location), F3 (P1, pool), F8 (map, retest, PASSes), REPORT.md (22 checks, case matrix), F4–F7, F9, then Q-owner-questions.md (questions for the owner).
2. **sim / dom outputs:** the trial pool refused this network's fresh profiles from 19:44 ET (F3).
   - Outputs are marked ***.sim.*** (the Blob the page builds for Download) or ***.dom.txt*** (the on-page preview).
   - One real download (Text .txt, 834 B, 19:41 ET) matched the *sim* size, but its folder was deleted by mistake before the rerun, so it is not included.
   - Rerun rows are in /workspace/deep/RERUN-AFTER-RESET.md and SIGNIN-NEEDED.md (#136 rows).
3. **Evidence:**
   - evidence/results/<run>/: log.json (requests, POST sizes, usage answers per step), summary.txt, blobs/ (*sim* + *dom*), screenshots.
   - evidence/analysis/ana136.json: canaries per output, EXIF per ZIP entry, docx core properties, Markdown links/raw HTML.
   - evidence/json: side.json, dup.json, loc.json, ui-map.json.
   - evidence/page: page text, JSON-LD, links, JS (pretty).
   - evidence/matrix: devices, locales, geos, axe.
   - evidence/blog, evidence/video: the live checks.
   - evidence/testfiles.
4. **Test data:** every *-SECRET-136 value, the GPS position, SECRET-MAKE-125 and the comment author are fake. Device IDs, Stripe IDs, OAuth parameters and UUIDs are redacted.
5. **Run notes:** there was no interruption and no other writer in the work folder. No ads were clicked. No real Office was available, so the A01 PowerPoint check is a rerun row.
