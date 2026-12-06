Sent: 2026-12-06 00:43 ET (America/New_York)

# FreeDailyPro reruns — 6 December 2026, v2

Guest / fresh-profile reruns of the open rows in `/workspace/deep/RERUN-AFTER-RESET.md`, in the requested order. UTC usage day 2026-12-6. Sent tool zips were not edited. #200 was not started.

## Priority changes

- **#197 Name Badge Maker — leftover R1 closed. No new P1.** Official Make of a long name plus `=1+2` charged 10→9. The formula prints as literal text (not 3). The 159-character name is sliced to 120 characters and wraps on the badge. No too-long toast. Trial mark present. Visitor-local CreationDate.
- **#196 Giveaway Winner Picker — no priority change.** R3 is verified (100,000-name paste shows `100000 entries` in 125 ms, uncharged at 0). R1 (Copy and unique Download at exactly 1 remaining) is still open: eight hunts were seven at 0 and one at 10, and the 10-use pool was not drained.
- **#183 Event Booth Manager — R3–R7 and R9 closed. No new P1.** Official lead CSV (filled, visitor-local timestamp) and a blank 2-page lead-sheets PDF with the trial mark, 1 use each. Official exhibitors.csv prepends a leading quote on formula companies. Copy summary charges 1 use; Blank CSV on the same visit did not. Official Save charges 1 use and still omits floor items and leads (existing F2, now confirmed on a real file). Fill of 200 booths places 27, uncharged. R8 (Add exhibitor typo rows) still matches the original form limitation.
- **#193 Event Tax Summary — R2, R4 and R5 closed. No new P1.** Copy at exactly 1 remaining (after a setup PDF 2→1 on the same visit) stayed at 1 and copied 398 characters. Receipt to Expense Sheet parses tax amounts from VAT / MwSt / TVA / CGST+SGST and does not invent tax from `PRIVATESALE TVAU`; GSTIN-as-vendor is the known F2. Receipt Maker and Purchase Order Generator use manual tax labels. Vendor Quote Manager and Booth Manager do not append `data.expenses`.

## Row results (short)

| Tool | Row | Result | Evidence |
|---|---|---|---|
| #197 | Long name / formula Make | Verified. 2,495 B `name-badges-5392.pdf`, sha256 `b6f13d08fdc19f17205094f315ed9a36c5c30cb44fe872eee3eca50e6ba596f4`. | `197/name-badges-5392.pdf`, `197/render/page-1.png` |
| #196 | R3 100k paste | Verified, uncharged at 0. `gw-count: 100000 entries`, 125 ms. | `196/r3-100k.png`, `196/result.json` |
| #196 | R1 exactly 1 remaining | Still open. | `196/run.log` |
| #183 | R3 lead CSV / lead-sheets PDF | Verified. CSV 2→1, PDF 1→0. CSV has the typed lead and a local captured timestamp. PDF is a blank 2-page pad with the trial mark. | `183/r3b-leadcsv-visitor-leads.csv`, `183/r3b-leadpdf-lead-sheets.pdf` |
| #183 | R4 formula re-export | Verified. Official CSV prepends a leading quote on SUM and HYPERLINK. | `183/r4-excsv-exhibitors.csv` |
| #183 | R5 Copy / Blank CSV | Verified. Copy charges 1 use; Blank template did not on the same visit. | `183/result.json`, `183/r5-blank-exhibitors-template.csv` |
| #183 | R6 Save project | Verified. `Sample-offsite.fdp-project.json` 9,909 B, 2→1. No floor, no leads. | `183/r6-Sample-offsite.fdp-project.json` |
| #183 | R7 per-file charging | Verified. Fill uncharged; official Copy / CSVs / lead PDF / Save cost 1 each. | `183/result.json`, `183/r3r6.json`, `183/r6.json` |
| #183 | R8 typo Add form | Still not kept. | `183/r8-typos.png` |
| #183 | R9 200 booths | Verified. 27 of 200 fit, 243/600 = 40.5%, toast, uncharged. | `183/r9-fill-200.png` |
| #193 | R2 Copy at 1 | Verified. Remain stayed 1, toast “Copied”, 398 characters, no cap. | `193/r2-copy-at1.png`, `193/result.json` |
| #193 | R4 sibling parsers | Checked. #170 amount parser works for VAT / MwSt / TVA / CGST+SGST; no tax from PRIVATESALE TVAU; GSTIN vendor is known F2. #148 / #146 are manual labels. | `193/r4-parse.json`, `193/r4-170-parsed.png` |
| #193 | R5 expenses write | Verified. #181 and #183 do not append expenses. | `193/result.json`, `183/r6.json` |

Pools this block: Professional contexts opened at 0 or 10; Premium contexts often opened at 2 on a new scope even after earlier Premium uses. Uses were spent only where a guest with uses appeared, and a full 10-use Professional pool was not drained to manufacture remain 1.

## Status

**DONE** — #197 leftover R1; #196 R3; #183 R3–R7 and R9; #193 R2, R4 and R5.

**IN PROGRESS** — #196 R1 (exactly 1 remaining) is still open. #183 R8 is still the original Add-exhibitor form limitation. Older open rows (195–184, 182, 181–150, and earlier) were not started in this block.

**BLOCKED** — none. Hunting stopped after the requested priority rows to avoid hammering the site.

**What Claude must do**
1. Leave the verified #197 formula / long-name Make as it is. Optional: show a notice when a badge field is sliced to 120 characters (today there is no toast).
2. Keep #196 R1 open until Copy and a unique Download can be isolated at exactly 1 remaining. Do not treat the earlier 2→0 unique-Download jump as closed.
3. On #183, store floor items and leads in the saved project file (existing F2, now confirmed on official `Sample-offsite.fdp-project.json`). The official formula-quote on exhibitors.csv and the lead CSV / blank lead-sheets PDF can stay as they are.
4. No new #193 code change is required from R2 / R4 / R5. The earlier R1 finding (a same-file PDF re-download that charged at 350 ms) remains a bug under the settled same-file rule and was not retested here.
5. Draw again at 0 on #196 remains uncapped (v2 P2, not repeated).

