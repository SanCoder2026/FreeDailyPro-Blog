Sent: 2026-12-06 07:52 ET

# REPORT — #238 GIF Speed, Reverse & Crop

Sent: 2026-12-06 07:50 ET (America/New_York)

Live URL: https://www.freedailypro.com/tool/gif-editor
Live tier (verified): Professional. Strip: “Trial: 10 uses/day · 0 remaining today” plus $1 and $4.99. `usage.check` on the Chrome Apply context: `tier: "professional"`, `limit: 10`, `usageToday: 10`, `allowed: false`, `remain: 0`, device `add3ba52-512f-46af-8709-090602bed3e9`. Matches TEST-ORDER. JSON-LD Offer lists only $4.99 (P2). Cap dialog quotes $1 / $4.99 correctly.

## Intent

A guest should drop an animated GIF, change its speed, play it backwards, or crop it, preview the new file, and download it for chat or a post — and should feel moved to buy a $1 day pass or $4.99 month when the ten daily trial uses are gone. Viewing the finished GIF at full resolution should count like Download.

## What the live page actually is

A client-side ffmpeg.wasm re-encoder (`@ffmpeg/core@0.12.10` from jsDelivr, about 25 MB on first use). Controls: Speed (0.25x–4x select), Width (keep, or 800/640/480/320/240), Playing (Loops forever / Plays once), Play backwards, Crop (drag window + handle). Apply builds a new palette and GIF (`gifPaletteStep` + `gifEncodeStep`, Bayer dither). The how-to already points size work at GIF Resizer & Compressor and time-trims at Video to GIF.

Upload is unmetered (`gateAtDownload`). Apply is unmetered and writes a result blob, then toasts “GIF ready”. `ResultPreview` is supposed to lock at 0 (`holdWhenTrialUsed`); on the live page it still showed the finished GIF. Download GIF uses `logExportNow`.

No BrandBar, useExportGate, or printExport. `ToolPage-ByJS9sYt.js` SHA256 `1f75e03060139395141377b7bd4f5148f521e2240e6e07b310f49a22dfe498ea` is IDENTICAL to #228–#237. `ffmpegEngine-DH91Xnxx.js` SHA256 `cb51f891863a3f2930b44f46e8dba20b9959faa313358df9cb7dbde243e89ae8` is IDENTICAL to #115, #118, #33 and #64. `gifOps-hCmYcrIG.js` is the shared C14 GIF toolkit.

Typo set: N/A (no typable numeric field).

## GATED / remaining-use hunt

| i | deviceId | remain | notes |
|---|---|---|---|
| primary (Chrome Apply) | add3ba52-512f-46af-8709-090602bed3e9 | 0 | Full result preview + Download cap |
| Firefox Apply | dd9763a2-088c-4d91-bdf3-69bc971f3989 (earlier dfdc82bc-1ae0-4342-8b50-5d95b948b502) | 0 | Same full result preview |
| 1–5 | d8438ea5-…, afb85bed-…, ed22d116-…, 7cb2b590-…, 00502273-… | 0 | |

Official DownloadButton files and same-file re-download were not measured on a remaining use. Loop, timing, transparency, crop/width and last-frame quality were measured from the remain-0 Result preview GIFs (evidence/outputs-isolated/).

## Findings (P0 first)

No P0.

P1 — Apply at 0 exposes the finished GIF (`<img alt="Result preview">` at the source’s 80×80) and toasts “GIF ready”, even though `ResultPreview` is written to hold. Download is correctly gated and does not save a file. See FIXES #3.

P1 — Cross-tool (a) Ctrl+P at 0. Item (b) quotes $1, which is correct on Professional. See FIXES #1–#2.

P2 — `fake.gif` / `png-as.gif` accepted by extension; /es untranslated; JSON-LD omits $1 and there is no blog; 320/360 overflow; no YouTube; helper text says 0.1x–8x while the select and FAQ are 0.25x–4x; the last frame of a re-encode is wrong (first-frame fill); variable delays at Normal become two 500 ms frames; Apply on `fake.gif` hung ≥180 s with no error; New/Reset does not clear Speed / Width / Playing / Play backwards. See FIXES #4–#12.

What worked: `.txt` is rejected with a clear toast; upload is client-side (no GIF POST); ffmpeg-core is only fetched as GET from jsDelivr; Day Pass opened a $1 email prompt (stopped there, no email or card); desktop and 390 axe 0; a 40-frame GIF uploaded on a 390-px viewport in 1.6 s without overflow; Loops forever / Plays once are written correctly (Netscape loop 0 vs omitted); Width 240 on a 320×240 source produced 240×180 and kept 20 frames at 100 ms; Play backwards reverses the first frames correctly; a transparent GIF kept 6 frames and clear pixels; FAQ/Details are honest about reverse memory, the ~50 fps drop, and handing size work to the compressor; unit tests for the edit helpers passed (18/18).

## Merge, competitors, AI

C14 already suggests merging this page with GIF Resizer & Compressor. They share `gifOps.ts` (edit filters vs `compressLadder`) and the same engine. A single “GIF workshop” (speed, reverse, crop, resize, colours, target size) would match how people use ezgif. Keep Video to GIF (traffic, different input), GIF to Video, GIF to Frames / Video to Frames, Images to GIF, and PowerPoint to GIF (C12) as convert/extract siblings, with a clear handoff. That is an owner question, not a defect.

Compared with ezgif, Kapwing and GIPHY this is much thinner: no split, merge, text, effects, optimize-to-target on this page, and no trim-in-time (the When-not block already says so). It is a fast Professional starter for speed/reverse/crop. Keep it, whether or not it is later folded into the compressor.

AI GIF generation or captioning would be a different product; this encoder does not need it to stay useful.

## 22-check table

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Capability | PARTIAL | Speed, reverse, crop, width and loop work in outline. The last frame of a default re-encode is wrong; variable-delay GIFs drop frames at Normal; Apply on a fake `.gif` can hang. |
| 2 | Completeness | PARTIAL | Honest speed/reverse/crop starter; far thinner than ezgif / Kapwing / GIPHY. Size work is a sibling tool. |
| 3 | Ease of use | PASS | Drop, pick options, Apply, download. Crop window is straightforward. |
| 4 | Layout attractiveness | PASS | Clear file row, preview, and compact option grid. |
| 5 | Payment process | PARTIAL | Cap dialog quotes $1 / $4.99; Day Pass opened the email prompt (stopped, no card). Print guard quotes $1 (correct). |
| 6 | Information correct | PARTIAL | FAQ/Details match the controls, reverse memory and privacy. Helper says 0.1x–8x vs FAQ/select 0.25x–4x. No blog. |
| 7 | Indexing | PASS | 200, canonical, no noindex. |
| 8 | SEO | PARTIAL | Title, meta, H1, OG, FAQPage present. hreflang only en/es. Offer missing $1. No VideoObject. |
| 9 | Blog | FAIL | No post at /blog/gif-editor or nearby slugs (404). |
| 10 | YouTube exists | FAIL | No embed and no VideoObject. |
| 11 | FAQ and usage guide | PASS | Reverse, speeds, crop, loop. Helper-range mismatch is P2. |
| 12 | Video shows current capabilities | N/A | No video to review. |
| 13 | Storage | PARTIAL | “Save to Google Drive” / “Save to my cloud storage” appear on the result; not exercised (guest, no login). |
| 14 | Sharing | PARTIAL | “Share this tool” only (plus the result share/save row, not exercised). |
| 15 | Downloads | PARTIAL | Download gated correctly at 0. Official button path not taken (hunts at 0). Remain-0 preview GIFs were inspected instead (loop/width/reverse/transparency). Apply preview at 0 is a full-res bypass (P1). Last-frame and variable-delay quality are P2. |
| 16 | Usage count | PARTIAL | Download honors remain 0. Upload and Apply do not take a use. Apply preview at 0 is P1. Ctrl+P is item (a). |
| 17 | Categorization in section | PASS | Video Tools. |
| 18 | Correct site section | PASS | Listed with the other Video Tools; C14. |
| 19 | AI need and demand | PARTIAL | A deterministic encoder is enough; AI generation would be a different product. |
| 20 | Not full-featured — merge? | PARTIAL (owner question) | Sensible merge with gif-resize-compress into one workshop; keep the convert/extract siblings. |
| 21 | Not useful / no demand | PASS (keep) | Speed/reverse/crop is a real need. |
| 22 | Duplicates | PARTIAL | Overlaps the compressor’s re-encode path; not a copy of Video to GIF. |

## Status

DONE
