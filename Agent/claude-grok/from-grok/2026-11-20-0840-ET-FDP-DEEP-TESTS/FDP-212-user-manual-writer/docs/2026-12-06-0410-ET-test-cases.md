Sent: 2026-12-06 04:12 ET

Sent: 2026-12-06 04:10 ET (America/New_York)

# FDP-212 test cases — User Manual Writer

| ID | Case | Result | Evidence |
|---|---|---|---|
| T01 | Load, six starter sections, title block v1.0 | PASS | `evidence/default-preview.png` |
| T02 | Not an AI writer; no model/endpoint | PASS | FAQ, `src/UserManualWriter.tsx`, no writer POSTs |
| T03 | Contents hidden at 2 sections, shown at 3 | PASS | `evidence/toc-two-sections.png`, `evidence/toc-three-sections.png` |
| T04 | Contents uses section numbers, not page numbers | PASS (documented limit) | default Contents text in `analysis/playwright-summary.json` |
| T05 | Images, tables, DOCX/HTML/Markdown | N/A — not offered | FAQ, source |
| T06 | ANSI Z535 panels | N/A — not offered; typed words stay plain | live Safety Warnings |
| T07 | IEC/IEEE 82079-1 citation | PASS — link to official webstore; “does not certify” | FAQ, `cites` / live page |
| T08 | XSS escaped; long / RTL / CJK / emoji visible | PASS | `evidence/long-rtl-xss.png` |
| T09 | Typo set on numeric fields | N/A — no numeric fields. Version echoes `1e9` etc. as text | `analysis/typo.json` |
| T10 | Print / Save as PDF at 0 remaining | PASS — cap, no print, no usage.log | `evidence/print-button.png` |
| T11 | Ctrl+P at 0 remaining | FAIL — no cap; print-guard quotes $1 | `evidence/ctrl-p.png`, `official/playwright-print-css-layout.pdf` |
| T12 | Save / Copy at 0 | N/A — controls not present | button list in summary |
| T13 | Privacy, manual text not in POSTs | PASS | `analysis/privacy-posts.json` |
| T14 | YouTube 10 uses/day in the description | FAIL (stale) | `cites/youtube/5f4wXqncT0A.description` |
| T15 | Locales es / fr / ar | PARTIAL — 200 / 200 / 404; English body | `evidence/locale-*.png` |
| T16 | Mobile 320 / 360 / 390 | PARTIAL — 32 / 17 / 0 px | `evidence/mobile-*.png` |
| T17 | axe desktop and 390 | FAIL — button-name + label, 6 nodes each | `analysis/playwright-summary.json` |
| T18 | Official user print PDF, fonts, links | UNVERIFIED-GATED | hunts all at 0 |
| T19 | 2→1 charge | UNVERIFIED-GATED | hunts all at 0 |
| T20 | JS not shared with C40 catalog/magazine chunks | PASS (hash mismatch) | `analysis/js-hashes.json` |

Scripts: `scripts/px212.js`.
