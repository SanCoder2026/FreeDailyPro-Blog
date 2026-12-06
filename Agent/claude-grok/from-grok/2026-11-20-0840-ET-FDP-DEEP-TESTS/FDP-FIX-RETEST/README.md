Sent: 2026-12-06 00:29 ET

Sent: 2026-12-06 00:26 ET

# FreeDailyPro fix retest — 6 December 2026

Guest / fresh-profile retest of claimed or open fixes. UTC usage day 2026-12-6. America/New_York (ET). No Admin, no card, no API/MCP. Official paths used real uses when a guest opened with uses; at-0 behaviour was tested when remain was 0.

A fix is verified-fixed only after this retest. Where a shipped fix is not on the live site, the row says "claimed fixed but still failing".

## Still failing

| Tool | Check | Result | Priority | Repro | Evidence |
|---|---|---|---|---|---|
| Presentation Converter (`presentation-converter`, #119) | Official .pptx→.ppt must not keep hidden Selection-Pane group text or SECRET-* document properties / LibreOffice producer | **STILL FAILS** (open P0 rerun, not a claimed close) | **P0** | Open as a guest with uses left. Drop `corpus/P01-privacy.pptx`. Convert, then Download the official `.ppt`. The file and a LibreOffice render of it still contain `SECRET-HIDDEN-GROUP` (visible on source slide 4 / PDF page 3) plus Title/Author/Subject/Keywords `SECRET-*`. Producer on the render is LibreOffice 25.2.3.2. | `live/119/official-P01-privacy.ppt` (555,520 B, sha256 `2608caf1c4ccd2b046598c8eb2fc78d1db2c552e49e8867bb3a8faa1274556f1`); `live/119/lo/official-P01-privacy.pdf` (pdfinfo Title/Subject/Keywords/Author SECRET-*; Producer LibreOffice); `live/119/lo/slide4-hidden-group.png` |
| PowerPoint to Images (`powerpoint-to-images`, #117) | At 0 uses, full-size grid pictures must not be saveable via right-click / src fetch | **STILL FAILS** — claimed fixed but still failing (unofficial path). Official ZIP Download at 0 now shows the cap dialog and saves no file (that path passed). | **P1** | Open as a guest at 0 remaining. Drop a deck, click Convert (uncharged). Grid JPEGs are 1920×1080 blob URLs. `contextmenu` is not cancelled. Fetch of `img.src` returns the full JPEG (37,433 / 63,030 / 29,396 B). | `live/c12-at0/117-grid-1.jpg` (37,433 B, sha256 `7d1d6f175443b0b817b92d68b6f0bd3e1cb92e86aa49a8f13f8edf778a97c438`); `live/c12-at0/result.json` |
| PowerPoint to Video (`powerpoint-to-video`, #118) | At 0 uses, a fetch of the player `src` must not return the full MP4 | **STILL FAILS** — claimed fixed but still failing (unofficial path). Official Download at 0 now shows the cap dialog and saves no file (that path passed). | **P1** | Open as a guest at 0 remaining. Click **Make the video** (uncharged). Player is 1280×720, 15 s, blob `src`, `controlsList` null. Fetch of the player src returns the full `video/mp4` (139,053 B), byte-identical to the 2026-11-30 player file. | `live/c12-at0/118-player-src.mp4` (sha256 `d4842eaa2e634aba906f92b56fbe3bdd07de510ee855280187211f5f6fd9e12b`); `live/c12-at0/118-retry.json`; `live/c12-at0/118-after-make.png` |
| Strict number reader on #191 Catering Quantity Calculator, #194 Booth Layout Planner, #196 Giveaway Winner Picker, Seating Chart (`seating-chart-planner`), #184 Merchandise (`giveaway-branding-manager`), Profit Ledger (`event-profit-ledger`), #197 Name Badge Maker, Run of Show (`run-of-show-cue-sheet`), Checklist (`event-checklist-planner`), Day-Schedule (`event-day-schedule`) | `'4.200'`, `'1e9'`, `'10-20'`, `'49,99'`, `'-1'`, `'7.5'` must be rejected or flagged with a notice | **STILL FAILS** — claimed fixed but still failing. No real notice on any of these boxes (ignore "Quick Buy" amber text; that is not a typo flag). Worst silent parses: `#cq-heads` `'49,99'` → `4999` and **5,499 starter portions**; `#mo-heads` `'49,99'` → `4999` and totals **$57,114.50**. `#cq-heads` `'7.5'` is used (9 starter portions). #197 and the checklist move box strip digits: `'4.200'`→`4200`, `'1e9'`→`19`, `'10-20'`→`1020`, `'7.5'`→`75`. Certificate Maker has no number/move box (N/A). | **P1** | Type each typo into the listed number/move box, Tab off, read the stored value and any computed total. | `live/fixes2/partial.json` (values); `live/fixes2/typo-*.png`; `live/fixes2/184-merch-typos.png`; `live/fixes2/rest.log` |
| Print at 0 trial uses (sample: catering-quantity-calculator, booth-layout-planner, giveaway-winner-picker, name-badge-maker, event-day-schedule) | Ctrl+P and `window.print` / browser-menu print must be blocked and show the cap dialog | **STILL FAILS** — claimed fixed but still failing. Remain was 0. Hooked `window.print` ran (`printCalled: 1`) with an empty dialog list. Ctrl+P does not go through the hook and also showed no cap dialog. | **P1** | Open each tool as a guest at 0 remaining. Call `window.print()` and send Ctrl+P. | `live/fixes/batch.json` (`print` array); `live/fixes/print-*.png` |
| Dietary & Access Summary (`dietary-access-summary`, #192) | `'eggplant'` and `'no eggplant'` must not match the egg allergy; `'egg'` and `'eggs'` must still match | **STILL FAILS** — claimed fixed but still failing. Both sides failed: eggplant / no eggplant still produce **Egg-free: 2 (safety, check with kitchen)** and also appear under Other notes; `'egg'` and `'eggs'` (present in the same 5-guest patch) do not appear as Egg-free or in Other notes. | **P1** | Patch `sessionStorage` `fdp-project-v1` guests to: dietary `eggplant`, `no eggplant`, `egg`, `eggs`, `no restrictions`. Reload the tool. Read the food sheet. | `live/fixes2/192-eggplant.png`; `live/fixes2/rest.log` |
| Visitor Lead Capture Sheet (`visitor-lead-capture-sheet`, #198) | A consent checkbox must be present for collected leads | **STILL FAILS** — claimed fixed but still failing. The form has Follow up (`lc-follow`) but no consent checkbox. (CSV at 0 did pass; see passed list.) | **P1** | Open the tool. Inspect the add-lead form for a consent control. | `live/fixes2/198-csv-at0.png`; `live/fixes2/rest.log` |
| PowerPoint Accessibility Checker (`accessibility-checker-powerpoint`, #120) | Flag shapes without alt text (rectangle / oval with empty descr) | **STILL FAILS** — claimed fixed but still failing for **shapes**. `A11Y-shapes-no-alt.pptx` reports "2 problems…": missing document title, missing slide title, and picture "Picture 4" has no alt. Rectangle 2 (`SHAPE-NO-ALT`) and Oval 3 (`OVAL-NO-ALT`) are not flagged. Summary says "0 of 1 picture, chart or diagram". Video-without-alt on GT01 slide 16 did pass (see passed list). This tool correctly refuses a .docx. | **P1** | Drop `corpus/A11Y-shapes-no-alt.pptx`. Read the findings list. | `live/rest3/a11y-shapes.png`; `live/rest3/result.json` (shapes hits); `corpus/A11Y-shapes-no-alt.pptx` |
| Email Signature Generator (`email-signature-generator`, #156) | Trial mark restored on official output | **STILL FAILS** — claimed fixed but still failing. Official **Download** is `email-signature.html` (903 B). Neither the file nor the on-page preview contains "Created with FreeDailyPro.com". Sign-in sheet and banner-sign marks did pass (see passed list). | **P2** | With uses left, fill a name/title/company and click **Download**. Search the HTML and the Preview card. | `live/rest3/156-email-signature.html`; `live/rest3/mark-156.png` |

## Passed (short list)

- **#117 official ZIP at 0:** first and second Download show the cap dialog ($1 / $4.99) and save no file. Same-ZIP-at-0 official path PASS.
- **#118 official MP4 at 0:** Download shows the cap dialog, no file. Official path PASS.
- **#198 CSV at 0:** after adding a lead (Maya, total 1), Download CSV at remain 0 shows the cap dialog and saves no file. PASS (owner decision 6). Consent still fails, above.
- **Word export (shared doc kit):** `#150` `expense-report-mileage-log` downloaded `expense-report.docx` (10,805 B, toast "Word file downloaded", remain 2→1). `#158` `business-plan-builder` downloaded `retest-co-business-plan.docx` (9,994 B, same toast, remain 2→1). Both open with python-docx (tables and headings intact). Claimed `Packer.toBlob` / nodebuffer fix is **verified-fixed** on these two tools. `#160` / `#161` share the kit but were not re-downloaded this pass (proposal Word stays disabled until the form is filled).
- **#120 video without alt:** GT01 slide 16, `Check Slide 16: video "Clip NoCaptions" has no alt text. (WCAG 1.1.1)`. PASS for video. (No audio-only corpus file was dropped; GT01 has no audio part.)
- **#120 docx refusal:** `A11Y-no-alt.docx` toast: "can't be used here. This tool takes .pptx, .ppt, .odp or .key files." Expected for this slug. PASS / N-A.
- **Trial mark #154** `open-house-sign-in-sheet`: official PDF, remain 10→9, pdftotext shows "Created with FreeDailyPro.com" on both pages. **Verified-fixed.** Evidence: `live/rest3/154-77-marker-lane-springfield-heights-il-62-sheet.pdf`.
- **Trial mark #225** `banner-sign-maker` (Premium): official `banner.png` 1200×300, badges in the top-right and bottom-right corners read "Created with FreeDailyPro.com". **Verified-fixed.** Evidence: `live/rest3/225-banner.png`.
- **Certificate Maker** typo check: N/A (no number or move box).

## Metered / rerun notes

Guests on UTC day 2026-12-6 often flickered to a full 10 (Professional) or 2 (Premium) uses in a new context. Official downloads in this pack used those uses. At-0 checks (#117/#118 unofficial and official, print, #198 CSV) were run on remain-0 contexts. No further metered rerun rows are required for the items in this pack. `#160` / `#161` Word downloads were not repeated after #150/#158 succeeded.

This pack does **not** start `RERUN-AFTER-RESET.md` or TEST-ORDER #200.

## Zip layout

- `README.md` — this file (still-failing table first)
- `docs/` — timestamped REPORT
- `corpus/` — P01-privacy.pptx, A11Y-shapes-no-alt.pptx, A11Y-no-alt.docx (GT01 is in live/rest3 references; a copy is under corpus if present)
- `live/` — 119 official output and LO render; 117/118 at-0 files; typo/print/192/198 screenshots and logs; Word, marks, a11y screenshots
- `scripts/` — Playwright retest scripts
