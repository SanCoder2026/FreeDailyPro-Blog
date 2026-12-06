Sent: 2026-12-06 07:29 ET

# REPORT — #236 Mockup Generator

Sent: 2026-12-06 07:28 ET (America/New_York)

Live URL: https://www.freedailypro.com/tool/mockup-generator
Live tier (verified): Professional. Strip: “Trial: 10 uses/day · 0 remaining today” plus $1 and $4.99. `usage.check` on the primary context: `tier: "professional"`, `limit: 10`, `usageToday: 10`, `allowed: false`, `remain: 0`, device `8f9c414d-f748-4a84-844d-9e38d02f0076`. Matches TEST-ORDER. JSON-LD Offer lists only $4.99 (P2).

## Intent

A guest should drop a screenshot, pick a simple device frame, adjust crop/zoom if needed, and download a PNG for a deck or post — and should feel moved to buy a $1 day pass or $4.99 month when the ten daily trial uses are gone. Viewing the finished mockup at full resolution should count like Download.

## What the live page actually is

Three frames drawn in code (no template images): Browser Window (1200 px wide, height follows the image plus a 44 px title bar), Phone (600×1220, notch, transparent corners), Tablet (900×1200, plain bezel). Phone/Tablet: cover-crop, drag, zoom 1.0–2.5×, Fit whole image (letterbox on white), Rotate 90°. Browser: exact fit, no pan/zoom.

Upload is unmetered (`gateAtDownload`). The preview canvas is the export bitmap (`max-h-[500px]` only shrinks the display). Download Mockup (PNG) calls `canvas.toBlob` then `downloadBlob`. Client-side `createObjectURL` + canvas; Privacy is accurate.

No BrandBar, useExportGate, coverCanvas, or printExport. `ToolPage-ByJS9sYt.js` SHA256 `1f75e03060139395141377b7bd4f5148f521e2240e6e07b310f49a22dfe498ea` is IDENTICAL to #228–#235. Wrapper `MockupGenerator-DCch7iUM.js` SHA256 `1d327b51b0cbc16764add3c1e3698b3a974646ae264ed2d066d2a2697eb62323` is unique.

Typo set: N/A (no typable numeric field).

## GATED / remaining-use hunt

| i | deviceId | remain | notes |
|---|---|---|---|
| primary | 8f9c414d-f748-4a84-844d-9e38d02f0076 | 0 | Full-res preview + Download cap |
| 0–3 | 14d340c2-…, 7179cc47-…, 788e0f26-…, 61bfda08-… | 0 | |
| 4 | e9b60efc-bc8b-4d2d-971f-3d34b3d974e2 | 10 | Upload did not take a use. Official `mockup-browser.png` 1200×944, 47,182 bytes, sha256 e0af3b141218ac181e9878f15a853b34e12176181ce9a3b930a268fb992daf17. Two same-file downloads ended at usageToday 1 (see FIXES gated note). |

Firefox preview context: `447183de-23a4-478c-8c51-d9dc1cdfb32d` (remain 0, canvas 1200×944).

## Findings (P0 first)

No P0.

P1 — Preview at 0 exposes full-resolution output (same pixels as the PNG). Upload is unmetered and client-side. Download is correctly gated and does not toast under the cap. See FIXES #3.

P1 — Cross-tool (a) Ctrl+P at 0. Item (b) quotes $1, which is correct on Professional. See FIXES #1–#2.

P2 — Tall Browser previews collapse to a ~42 px sliver; bogus `.png` bytes can leave a blank 300×150 canvas; /es untranslated; JSON-LD and blog omit $1 (blog also omits 10/day, though sizes are accurate); 320/360 overflow; YouTube flags (`video_title_has_free`, `description_has_free`, `title_card_has_free`, `end_card_has_free`); VideoObject name/date mismatch. See FIXES #4–#9.

What worked: output sizes match the FAQ; Phone/Tablet corners are transparent; EXIF orientation 6 is honored (1200×2444, red on the right, blue on the top); `.txt` is rejected with a clear toast; 3000×2000 upload worked in ~1.6 s with no image POST; Rotate and Fit work; desktop and 390 axe 0; mid-video UI matches; FAQ/Details are honest about the three generic frames and print-object limits.

## Merge, competitors, AI

Do not merge with #232 Social Media Asset Formatter (platform crop/resize), Book Cover Maker (print wrap, bleed, barcode), or other design tools. This is the only device-frame mockup in the catalog. “Next: Social Media Asset Formatter” on the page is a sensible handoff, not a duplicate.

Compared with Smartmockups, Placeit and Mockuuups this is much thinner: three generic CSS-drawn frames, no photoreal scenes, hands, desks, or print objects (the When-not block already says so). It is a fast Professional starter for a portfolio or deck. Keep it. AI scene generation would be a different product; it is not required to keep this tool.

## 22-check table

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Capability | PASS | Three frames, drag/zoom/fit/rotate, EXIF, transparency, client-side compose. Tall-preview UX is P2. |
| 2 | Completeness | PARTIAL | Honest three-frame starter; far thinner than Placeit / Smartmockups / Mockuuups. |
| 3 | Ease of use | PASS | Drop, pick a frame, download. Phone/Tablet controls appear only when needed. |
| 4 | Layout attractiveness | PASS | Simple, clear frames. Tall sources preview poorly (P2). |
| 5 | Payment process | PARTIAL | Cap dialog quotes $1 / $4.99 (testers stopped, no card). Print guard quotes $1 (correct). |
| 6 | Information correct | PARTIAL | FAQ/Details/blog sizes are accurate. Blog and JSON-LD omit trial prices. |
| 7 | Indexing | PASS | 200, canonical, index. |
| 8 | SEO | PARTIAL | Title, meta, H1, canonical, FAQPage + VideoObject present. hreflang only en/es. Offer missing $1. VideoObject name/date mismatch. |
| 9 | Blog | PARTIAL | /blog/mockup-generator exists and matches frames/sizes; omits 10/day and $1 / $4.99. |
| 10 | YouTube exists | PASS | `eLgHCBuT9Pk` is embedded. |
| 11 | FAQ and usage guide | PASS | Crop, frames, Fit, resolution, Rotate, privacy. |
| 12 | Video shows current capabilities | PARTIAL | Mid-video matches. Flags and metadata issues: FIXES #9. |
| 13 | Storage | N/A | No project file; object URL lives in the tab. |
| 14 | Sharing | PARTIAL | “Share this tool” only. |
| 15 | Downloads | PARTIAL | Download gated correctly at 0. Official 1200×944 PNG obtained on a remaining use. Preview at 0 is a full-res bypass (P1). |
| 16 | Usage count | PARTIAL | Download honors remain 0. Upload does not take a use (intended with `gateAtDownload`). Preview at 0 is P1. Ctrl+P is item (a). |
| 17 | Categorization in section | PASS | Design & Marketing. |
| 18 | Correct site section | PASS | Listed with the other design tools. |
| 19 | AI need and demand | PARTIAL | Manual compose is enough; photoreal AI scenes would be a different product. |
| 20 | Not full-featured — merge? | PASS (keep separate) | Do not merge with #232 or Book Cover Maker. |
| 21 | Not useful / no demand | PASS (keep) | Device mockups are a real need. |
| 22 | Duplicates | PASS (no merge) | Only device-frame tool in the catalog. |

## Status

DONE
