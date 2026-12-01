Sent: 2026-12-01 13:26 ET

# F2 · P2 · Charging (blog says Copy is not metered; it is locked at 0), Save project locked at 0, Ctrl+P prints the report, no mark notice · 2026-12-01 13:25 ET

**Real charging with uses: not captured.** The Professional pool stayed at **0 remaining today** for every fresh guest from 13:10 ET through packaging (probe, side, dom, and the charge loop `live/charge/charge.json`). No trial PDF and no charged Copy were saved.
- **At 0 (verified):** Copy text, Download PDF and Save project each open the cap dialog; no file; the clipboard stays empty.
- **Preview** is live and uncharged. **Ctrl+P** at 0 prints the full preview (3 pages).
- The blog sentence “Copy text is not metered” is **not** what the code or the 0-use gate does.
- Rerun when the pool has uses: RERUN-AFTER-RESET.md R2–R7.

**At 0 uses (verified, real page, 13:19–13:20 ET):**
- Copy text, Download PDF and Save project each open the cap dialog. No file. The clipboard stays empty (`clipboardAfterCopy0` was empty with clipboard permission granted).
- The cap dialog uses the usual sentence: "You've used today's 10 trial uses (shared by all Professional Tools)… Either pass removes the “Created with FreeDailyPro.com” mark from your PDFs and images." That wording fits this tool (it has a PDF).
- The on-page preview is not gated. Ctrl+P at 0 produced a 3-page letter print-out of the form, the trial strip, and the **full preview** (Sample offsite figures, including $2,121.70). There is no print layout (Q5).

**Blog vs code.** *Write an Event Closure Report PDF* says: "Copy text is not metered; the PDF download counts as one usage." The code disagrees: Copy goes through `gateShare` → `checkExport` then `tryUse()` after a successful copy, and at 0 it is blocked. Confirm the Copy cost with uses on the rerun (R3).

**Mark (from code and sim; real stamp UNVERIFIED-GATED until a trial PDF is captured):**
- `event-closure-report-maker` does not match the PDF exemption regex (`sign` and the other exemption words are absent). A trial PDF should carry the “Created with FreeDailyPro.com” badge at the bottom right of each page. A sign-off block is not on this report (that is a different thing from the exemption word).
- The shared “This download will carry a small … badge” notice (`data-testid=trial-mark-notice`) was **not on the page** (this tool uses its own Download PDF button). Guests may not be told about the mark before they pay for a use (Q6).
- Sim PDFs are unmarked (the stamp is applied in the download helper). Footer “Zelda Harbor Gala   1 / 4” is centred at y ≈ 28. On a short name it sits left of where the badge would be; a long event name could collide. Confirm on a real stamped file (R7).

**Preview** is a live text box, not a charged Test page.

Evidence: `live/dom/dom.json`, `live/dom/ctrlp-print.pdf`, `now/js/useShareGate.pretty.js`, `now/js/EventClosureReportMaker.pretty.js`, `blog/write-event-closure-report-pdf.txt`.
