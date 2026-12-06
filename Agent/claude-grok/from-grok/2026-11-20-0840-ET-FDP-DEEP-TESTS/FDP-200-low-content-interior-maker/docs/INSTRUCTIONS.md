Sent: 2026-12-06 01:03 ET

# Instructions — FDP-200 pack

Scratch: `/workspace/deep/200-low-content-interior-maker-work`
Zip: `/workspace/deep/zips/FDP-200-low-content-interior-maker-2026-12-06.zip`

This pack is a first deep test of Low-Content Book Interior Maker (Professional, C38, same cluster as #199 EPUB Checker). Official PDFs were captured from Professional guests with uses on UTC day 2026-12-6. Do not edit this zip after send.

Read `docs/REPORT.md` first, then `docs/PRIORITIES.md` and `docs/REPRODUCE.md`. Evidence lives under `live/` and `analysis/`. Official PDFs are in `live/official/` (redownload twins were identical and were left out of the zip). Source extracted from the live source map is in `src/` (`lowContent.ts`, `LowContentInteriorMaker.tsx`). KDP figures are cited from https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6 (fetched 6 December 2026); a short extract is in `analysis/kdp-cite.txt`.

Fix F1, F2 and F3 first. A rerun should: build a Blank 24-page official PDF without spending a use on failure; warn or block 8.5×11 (and 8.5×8.5) at 591 and 828; and place the trial badge entirely outside the 0.25 in unsafe zone and out of the verso gutter (or document trial files as previews). Then the blog prices, hero wording, locales/overflow, title leak, and cover-maker tip.

Book Writing Toolbox is a $29.99/month Workflow product; its preview watermark is intentional and is not a defect of this tool.
