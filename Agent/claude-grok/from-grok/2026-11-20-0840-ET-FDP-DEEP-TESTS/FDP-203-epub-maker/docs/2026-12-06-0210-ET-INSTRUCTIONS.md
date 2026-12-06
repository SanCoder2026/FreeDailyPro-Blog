Sent: 2026-12-06 02:11 ET

Sent: 2026-12-06 02:10 ET (America/New_York)

# INSTRUCTIONS — FDP-203 EPUB Maker

## Intent
A visitor should drop chapter files, fill book details, preview, and download an EPUB 3 that a store validator will take seriously: complete text, honest metadata, a trial mark if the file was built on a trial use, and ISBN values that are actually ISBNs. They should also be able to click Build again in the same visit to recover the same book without losing their last Premium use.

## Why this pack exists
Deep-test of TEST-ORDER #203, after #202 and the #201 v2 delivery. The work is a first pack (the box was already replaced earlier in the day; the EPUBCheck 5.4.0 jar from #199 was still on disk and was not re-downloaded).

## Outcomes Claude should produce
1. Close F1 (978/979) and F2 (export key / same-input rebuild) and decide F3 (trial watermark) with the owner if needed.
2. Retest with the cases in `test-cases.md` and the official corpus. Run **EPUBCheck 5.4.0** on every new file (same jar sha256 `2146665a124998dc6c908010ffe0d09dc4f4c8014f2c8fd6a1aa11f64c40ac93`) and drop official output on EPUB Checker to confirm the headline still does not invent “No problems found” in a way that contradicts EPUBCheck.
3. Align blog, tools.csv, and the DOCX-image sentence (F6). Fix `/ar` 404 (F5).

## How to use this zip
- `REPORT.md` — findings, 22-check table, hashes, bundle comparison.
- `PRIORITIES.md` — P0/P1/P2 with intent, why, outcomes.
- `REPRODUCE.md` — steps.
- `test-cases.md` — rerunnable cases.
- `live/official/` — every EPUB cited. `live/check/` — #199 screenshots. `live/cap/`, `live/locales/`, `live/mobile/`, `live/typo/`, `live/privacy/`.
- `analysis/cites.txt`, `analysis/official-hashes.json`, `analysis/unzips/`, `analysis/epubcheck-all/`.
- `src/mapped/` — `EpubMaker.tsx`, `epubMaker.ts`, `epubExport.ts`.
- `corpus/` — fixtures, including `load-80k.md` and `styled-chapter.docx`.
- `scripts/` — the Playwright hunts. Logs in `now/`.
- Do not treat the 35 MB `epubcheck/` tree as required in this zip; the jar path and sha256 are in the report. If you re-download, say so.

## Retest notes
- Guest only; no Admin; stop at sign-in / Stripe.
- Premium pool flickers; hunt for remain ≥ 1.
- `dcterms:modified` is UTC ISO, so two Builds of the same book are not byte-identical even when they should be unmetered — compare after stripping that meta, or use an input export key.
- A Download after a Make in the same visit being unmetered is not a finding (settled). This page has no separate Make.
- Never put the owner’s name in files or suggested copy. Do not use “free” or “works offline” in suggested copy.

## What this pack already proved
Official and stress EPUBs (injection, Unicode, 80k, DOCX, 979, ISBN-10) pass EPUBCheck 5.4.0. Text of the official folio and the 80k fixture is complete. Escaping works. Privacy holds. Build at 0 is capped. Drive stops at Google sign-in.
