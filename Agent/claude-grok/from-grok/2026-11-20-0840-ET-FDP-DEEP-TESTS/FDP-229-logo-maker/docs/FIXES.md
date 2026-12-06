Sent: 2026-12-06 06:42 ET

Sent: 2026-12-06 06:41 ET

# FIXES — #229 Logo Maker (live tier: Premium, 2 trial uses/day, $3 day pass, $9.99/month)

One row per defect. The evidence paths are relative to this folder. Live usage.check returns tier `premium`, limit 2; the cap dialog quotes $3 / $9.99.

| # | Sev | Page/URL | Steps | Expected | Actual | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | P1 | https://www.freedailypro.com/tool/logo-maker | Reproduces cross-tool item (a), see consolidated list `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md`. | See consolidated list. | See consolidated list. Evidence: evidence/playwright-print-at0.pdf sha256 5d82cdb44a2c15644aff7dee4119fd61cec278d5c0143518b18178c731188bc0. | See consolidated list. |
| 2 | P1 | https://www.freedailypro.com/tool/logo-maker | Reproduces cross-tool item (b), see consolidated list `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md`. Live tier is Premium, so the guard should quote $3. | See consolidated list. | See consolidated list. Evidence: analysis/print-guard-snippet.txt; evidence/playwright-print-at0.pdf sha256 5d82cdb44a2c15644aff7dee4119fd61cec278d5c0143518b18178c731188bc0. | See consolidated list. Quote $3 on this page. |
| 3 | P1 | YouTube `KRoAYZz2kOs` on the tool page | Watch the embed, or open youtube/video-flags.json, youtube/contact-sheet.jpg and youtube/review-frames/s001.jpg (do not quote the title, title card, end card or description). | 2 trial uses/day and $3 / $9.99; no banned marketing word; the ZIP pack and variants are shown. | `video_title_has_free` is true. The title card and end cards also use that word. The description omits 2/day and the prices. | Replace the video and review the JSON-LD VideoObject name and uploadDate (2026-08-22 vs 2026-09-30). |
| 4 | P2 | Save design at 0 remaining | Click Save design. | No success toast if the file was not saved. | “Design saved to a file on your device.” appears while the cap dialog is open (evidence/gate-save-design.png). PNG / SVG / ZIP already call `checkExport()` first. | Await the gate; toast only after a real save. |
| 5 | P2 | Details “How to use Logo Maker” vs `downloadPng` | Read Details and the downloadPng source. | The documented size matches the file. | Details say 512×512; the code writes 1024 px. Official file UNVERIFIED-GATED. | Change the sentence or the download size. |
| 6 | P2 | Pattern style helper (`LogoMaker.tsx:152`) | Choose Pattern. | The helper matches the FAQ (fifteen bits can collide). | It says the pattern is “guaranteed distinct.” FAQ and Limitations allow matches. | Use the FAQ wording. |
| 7 | P2 | logo pack README.txt | Open the README in a logo pack (source: `packReadme` in logoPack.ts). | Lucide ISC attribution is present. | Privacy names Lucide; the README does not include a copyright notice. Official pack UNVERIFIED-GATED. | Add a short ISC notice for the icon set. |
| 8 | P2 | JSON-LD SoftwareApplication | Read the Offer. | $3 and $9.99. | Only $9.99. | Add a $3 day-pass Offer. |
| 9 | P2 | https://www.freedailypro.com/es/tool/logo-maker | Open /es. | The tool UI and H1 are in Spanish. | Trial strip is partly translated. H1, title and buttons stay in English. evidence/locale-es.png. | Translate the remaining strings. |
| 10 | P2 | Tool page at 320/360 px; trial PNG/SVG; Brand Kit handoff | Resize; inspect builders; look for BrandBar or “Use in Brand Kit.” | No overflow; trial mark inside the trim if stamped; a brand-token handoff, or at least a correct profile-colour pointer. | Overflow 329 / 377; no trial-mark call in `buildLogoSvg` / `svgToPng`; no `fdp-brand-tokens-v1` / BrandBar; source error points at the Invoice Generator (`LogoMaker.tsx:117`). | Constrain the header; add the shared badge or document an unstamped export; wire BrandBar / Brand Kit, or retarget the profile-colour message. |

GATED (not defects): official PNG / SVG / ZIP from a remaining use, same-file re-download, and official favicon/social pixel sizes are unverified because all 5 guest hunt contexts (plus the product, mobile, /es and Firefox windows) opened at 0 (device ids are in the REPORT). WebKit / iPhone was not run on this box. The typo set is N/A (no size/spacing/hex fields). Details, FAQ and the live/engine SVGs do not use the banned marketing word. The C37 keep / handoff / Premium-depth question is in the REPORT, not this table.
