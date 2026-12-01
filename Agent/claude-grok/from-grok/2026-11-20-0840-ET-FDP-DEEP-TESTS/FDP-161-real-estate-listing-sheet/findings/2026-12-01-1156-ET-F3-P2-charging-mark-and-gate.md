Sent: 2026-12-01 11:57 ET

# F3 · P2 · Charging, mark over the agent contact line, and the gate · 2026-12-01 11:56 ET

**Real:** UNVERIFIED-GATED. From 11:23:46 to 11:56:06 ET, 35 fresh guests all showed "0 remaining today" for Premium, so no real flyer was saved. The use count per download, the same-file re-download (keyed gate) and the mark on a real PDF are not measured. Rerun rows: RERUN-AFTER-RESET.md R1–R10.

**At 0 uses (verified, real page):** "Download flyer PDF" calls `usage.check` only, and the cap dialog opens; no file is saved:
"Today's trial uses are done · Your input stays where it is, but downloading needs a pass. You've used today's 2 Premium trial uses (shared by all Premium Applications). To keep going, activate a plan: Monthly for $9.99, or a Day Pass for $3. Either pass also unlocks every Professional Tool and removes the “Created with FreeDailyPro.com” mark from your PDFs and images."
Input and photos stay on the page.

**Mark (predicted from the site's stamp code; real file gated):**
- `real-estate-listing-sheet` matches no exemption word, so trial PDFs get the bottom-right badge. The exemption words are compress, password, protect, unlock, decrypt, repair, redact, sign, linearize, pdf-a, bookmark, bates and exhibit; "listing" and "sheet" contain none of them.
- The badge is 20 pt high and 14 pt from the bottom-right corner (x 449–598, y 14–34 pt on Letter).
- The flyer's agent band puts the contact line (phone | email | website) at y = 31 pt.
- With the default inputs, the badge covers the lower part of **"harbor-realty.example.com"**. With a longer email or website, it covers the email and website completely (`analysis/predicted-badge-*.png`).
- The "Equal Housing Opportunity" and "Information believed accurate…" lines sit above it (y 58 and 45) and stay clear.
- A4 is clear with these inputs.
- Placement fix only: move the agent contact line up, or reserve the bottom-right slot.

**Ctrl+P / preview:** not a bypass. There is no flyer preview; the browser's print gives 3 pages of the web form (photos as thumbnails, fields as typed), with no flyer layout, no Equal Housing line and no payment box (`live/dom/ctrlp-print.pdf`).

**Not charged:** wording flags, the price hint and the on-page payment.
