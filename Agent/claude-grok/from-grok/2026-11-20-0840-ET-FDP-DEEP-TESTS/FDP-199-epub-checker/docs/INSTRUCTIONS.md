Sent: 2026-12-06 00:10 ET

# Instructions — FDP-199 EPUB Checker package

## What this is

A deep test of https://www.freedailypro.com/tool/epub-checker (TEST-ORDER #199, Professional, cluster C38), run 5–6 December 2026 (America/New_York). The page is a browser-side EPUB pre-check, not W3C EPUBCheck.

## How to read it

1. `docs/REPORT.md` — intent, official files, findings, the 22-check table, suggested visible copy, engine hashes.
2. `docs/PRIORITIES.md` — P0 (none) then P1 / P2 / P3, with owner questions.
3. `docs/REPRODUCE.md` — steps to replay each finding.
4. `docs/test-cases.md` — reusable cases and the corpus IDs.
5. `evidence/` — official `.txt` reports, screenshots, corpus, EPUBCheck logs, oracle comparison, source extracts, probe/FAQ/axe JSON.

## How to retest

- Use a guest or a fresh profile. Do not touch a signed-in private window.
- Checking a file is unmetered. Spend Professional uses only on Download report and Copy report.
- The Professional pool can flicker: a new context may open at 10 remaining even after other guests are at 0 (UTC day `2026-12-6` in this run).
- Replay F1 with the corpus in `evidence/corpus/` and, if available, EPUBCheck 5.4.0 as the oracle.
- At remain 0, confirm the cap dialog still shows $1 and $4.99, and that the on-page report is still readable.
- Do not enter payment, email, or Admin.

## What was not run

- No 50 MB / zip-bomb file (thresholds taken from source; the package stays under 20 MB).
- No WebKit / Firefox matrix on the live drops (Chromium only).
- Save to Google Drive / my cloud storage stopped before sign-in.
- No Ace by DAISY or Pagina EPUB-Checker comparison beyond live-verifying that those products are not on this page.
