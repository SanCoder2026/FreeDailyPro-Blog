Sent: 2026-12-01 10:02 ET

# F1 · P2 · The trial limit only guards the button: the browser's own print makes the same sheet at 0 uses · 2026-12-01 10:01 ET

**Where:** "Print / Save as PDF" is the only output. The button calls the usage gate and then `window.print()`. The page's print stylesheet (`@media print`, hides everything except `#disclosure-print-area`) is always present.

**Evidence:**
- **dom (09:00 ET, guest at "0 remaining today"):** the button opens the cap dialog and `window.print()` is not called. Rendering the same page with print media (what Ctrl+P / browser menu → Print does, no button press) produced `live/dom/ctrlp-print.pdf`: the complete worksheet, 2 pages, every field, signature lines, no mark.
- The live preview on the page is the full document as well.

**Why it matters:** the Premium limit and passes buy nothing a user cannot get with Ctrl+P; the cap dialog's promise (a pass "removes the mark from your PDFs") does not apply because the printed sheet is never marked.

**Charging (real):** No guest with uses left appeared in 70 fresh guests (08:54–09:59 ET), so the charge with uses left is from code, not live: the button calls the shared `logUsageNow` → `tryUse`, which remembers an allowed tool for the rest of the page load, so the code predicts one use per page load (a second press, or an edit and press, on the same page takes none; a reload and press takes one more) and no double count. RERUN R1–R3 confirm this when the pool flickers.

**Fix (owner decision, Q1):** either treat this as a no-charge helper (move to Professional or ungated), or produce the file in the page (a PDF built and saved by the tool, gated and marked like other Premium outputs) and keep the print stylesheet only for paid users.
