Sent: 2026-12-01 08:52 ET

# F3 · P2 · Each file costs a use, and Back up is locked at 0 uses · 2026-12-01 08:51 ET

**Real (07:45:49 ET, pool at 2):** Download PDF → 1 left (1 usage log); Download PDF again for the same, unchanged plan → 0 left (1 more log). Both files identical apart from build time.

**Code:** `checkExport()` is called on every PDF, Word and Back up click (no per-plan or per-page memory, unlike the Professional tools, which charge once per page load).

**Back up costs a use (real, 08:17:07 ET):** with 2 left, Back up saved `business-plan-builder-backup.json` (the whole plan) and the strip went 2 → 1; the PDF then took the last use.

**Back up at 0:** at 0 uses Back up opens the same cap dialog ("downloading needs a pass") and no file is made. The plan lives in this tab only and is erased when the tab closes; the page and FAQ tell the user to use Back up to keep a copy. So after two PDFs a trial user cannot save their work at all.

**Effect:** with 2 uses a day, a user who downloads a PDF, fixes a typo and downloads again has nothing left for Word (once fixed) or a backup.

**Fix (suggested, owner decision Q1/Q2):** charge once per plan per day (or per page load) across formats and re-downloads; do not gate Back up (it is the user's own data, not an output).
