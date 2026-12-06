Sent: 2026-12-06 12:31 ET

# REPORT — #262 ACX Audiobook Checker

**Status: DONE**

Sent: 2026-12-06 12:29 ET
URL: https://www.freedailypro.com/tool/acx-audiobook-checker
Live tier: Professional Tool, 10 trial uses/day, $1 day pass, $4.99/month. Confirmed from the live strip and from the page’s own `usage.check` (`tier: "professional"`, `limit` 10, `usageToday` 10, `allowed: false`). Premium prices ($3 / $9.99) are not used on this page.
Shell: **own** — `AcxChecker` + `acxCheck` (Web Audio decode and measure). Shared `ffmpegEngine` is used only by Fix and was not invoked. Not VideoEditTool, not useMediaJob. The drop handler runs `L(file)` first, then `logUsageNow()`; if that fails, the file is cleared and the table is not shown. Item (c) is a PASS.
Cluster: Audio Tools, no TEST-ORDER cluster (row 299). Author / loudness siblings: #16 audio-normalizer, #261 volume-booster, #265 noise-remover. Shared chrome: Usage strip and ToolPage (identical to #255–#261). See `analysis/js-hashes.md`.
Blog: `/blog/check-acx-audiobook-levels-before-upload` (200, 24 Oct 2026). YouTube: none on the page (channel link only).

Uses spent: **0**. Official Download and Fix were not taken (keep-min). A single `FIXES.md` lives under `docs/`. There is no `official/FIXES.md`.

## P1s
1. Ctrl+P at remain 0 — cross-tool (a): Share this tool, Quick Buy, and Open from Google Drive still show beside the $1 print notice. `evidence/print-at-0.jpg`.

Item (c) is a PASS on the remain-0 path: dropping a file opens the cap dialog and does not show an RMS/peak/noise table, a Fix button, or a download (Chromium and Firefox). Item (b) is a PASS: the print guard already quotes $1 on this Professional page. Cross-tool items (a)/(b)/(c) are cited from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and `FDP-FIXES-ADDENDUM-219-239`.

## 22-check (short)
1 Capability PASS · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PARTIAL · 5 Payment PASS · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog PARTIAL · 10 YouTube exists FAIL · 11 FAQ PASS · 12 Video review N/A · 13 Storage PASS · 14 Sharing PASS · 15 Downloads N/A · 16 Usage count PASS · 17 Categorization PASS · 18 Section PASS · 19 AI PARTIAL · 20 Merge PARTIAL · 21 Useful PASS · 22 Duplicates PARTIAL.

The checker’s published numbers match the usual ACX set (RMS −23 to −18, peak ≤ −3, noise ≤ −60, 44.1 kHz, 192 kbps+ CBR, head 0.5–1 s, tail 1–5 s, 120-minute max). About, FAQ, Details, and the blog all say a pass is not an approval. Gaps: no minimum chapter length, no mono/stereo row (`channelMode` is parsed but unused), FAQ/Details lists omit room tone even though the table measures it. At remain 0 the table is gated correctly; decode still runs first (P3). No typable fields (typo set N/A). Blog is honest but omits $1 / $4.99. No walkthrough. H1 stays English across locales; `/ar` is 404. Slight 320/360 overflow. axe is clean. Visible related tools omit Normalizer, Volume Booster, and Noise Remover.

## Competitors and AI demand
ACX’s own help docs, iZotope RX / Insight, Auphonic, Audacity plus a level meter, Crave & Lamb / other ACX-prep services, and in-site Normalizer, Volume Booster, and Noise Remover. This page’s edge is a true in-browser chapter table against the ACX numbers, an honest “not an approval” line, a Fix that builds a 44.1 kHz 192 kbps CBR MP3, and a $1 day pass. Gaps: no walkthrough, no book-level consistency pass, no min-length or channel row, and decode still happens at cap before the gate.

Later demand: a multi-chapter consistency report (same channel format and a tight RMS spread), a hand-off to Noise Remover when the floor fails, and an optional signed-in “listen for opening/ending issues” AI review that stays clearly separate from the on-device meter. Do not let an AI score be phrased as ACX approval.

## Merge with #16, #261, and book-publishing tools
Keep the jobs distinct. This tool measures published ACX RMS/peak/noise/format numbers and can render a delivery MP3. #16 audio-normalizer aims at LUFS targets (podcast / Spotify / EBU), which Details correctly say is not how ACX numbers are written. #261 volume-booster applies a user-chosen dB gain. Noise Remover is the right pre-step when the floor fails. Book Writing Toolbox is a Workflow Product with its own pricing (the cap dialog already says Day Pass does not include it); ISBN Checker and EPUB Checker are related author utilities, not the same engine. Do not merge this into the normalizer or the toolbox. Put Normalizer, Booster, and Noise Remover in the visible related row with a when-to-use line. A “for authors” landing is optional only if ACX check, ISBN, and EPUB stay obvious.

## CLAUDE MUST
Do not regress the remain-0 gate: after analysis, `logUsageNow()` must still block the results table, Fix, and download (item (c) is a PASS; a full ACX report or a fixed MP3 at remain 0 would be P1, a sample report P2). Optional hardening: call `logUsageNow()` before `decodeAudioData`, and do not tell the guest their input is “still here” if the file was cleared. Shared print (a): hide leftover Share, Quick Buy, and Open from Google Drive in print media. Shared print (b): $1 is correct on this Professional page and must stay tier-aware ($3 on Premium). Keep the honest “numbers are not an approval” wording on the page, FAQ, and blog; do not imply ACX, Audible, or Amazon affiliation. Do not merge this into #16, #261, or Book Writing Toolbox. Add a minimum-length row and a mono/stereo row; list room tone in the FAQ/Details check lists. Publish or refresh the blog with $1 / $4.99 / 10 trial uses. Translate H1, blurb and controls; fix `/ar`; put the full hreflang set in the document source. Tighten 320/360 overflow. If a YouTube walkthrough is added, it must show the live table, the no-approval line, and the live prices. Surface Normalizer, Volume Booster, and Noise Remover in the visible related list.
