Sent: 2026-12-01 19:16 ET

# Rerun after the Premium pool resets (midnight UTC)

- R1. 12-click rapid same-file re-download on the official arrivals PDF; compare display remain vs `usageToday`. Carry-over from #185 (12 clicks, 6 uses) and #188 (3 actions, 2 uses). UNVERIFIED-GATED this run (later contexts opened at 0).
- R2. Official typo exports: itinerary PDF/Word/ICS and arrivals PDF/CSV after filling `<script>`, quotes, `&`, CRLF, CJK, Arabic and emoji. Check escaping and PDF font coverage. On-page typo preview was uncharged and showed the script as text. UNVERIFIED-GATED for files.
- R3. Official timezone ICS and CSV. Independent instant check of a DST change, an overnight / date-line example, and all-day exclusivity / TZID / folding. On-page NY 19:08 EST 1 Dec 2026 → London 00:08 2 Dec already PASSed. UNVERIFIED-GATED for files.
- R4. Official arrivals CSV, itinerary Word and `.ics`, budget “Save as text,” packing “Copy List.” Capture when a guest still has uses. UNVERIFIED-GATED.
- R5. Copy and Save project charging while remain > 0 (display vs `usageToday`). At 0, Copy Full Itinerary left the clipboard unchanged and Save was blocked by the cap dialog. UNVERIFIED-GATED with remaining uses.
- R6. Budget field `4.200` (accepted in Planned $ while length/travelers were invalid, so totals stayed dashes). Confirm whether it is 4.2 or 4,200 once totals compute. Long itinerary (30+ days, 100+ items) PDF page breaks. UNVERIFIED-GATED for the official long PDF.
- R7. Budget step wording “Copying, saving or printing uses 1 per visit” vs the pack FAQ “each export counts one usage” and the owner per-export rule. Live-check whether two budget actions in one visit cost one use or two.
