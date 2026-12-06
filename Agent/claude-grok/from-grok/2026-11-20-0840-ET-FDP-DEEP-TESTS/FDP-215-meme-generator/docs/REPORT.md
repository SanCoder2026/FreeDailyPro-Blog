Sent: 2026-12-06 04:38 ET

Sent: 2026-12-06 04:37 ET (America/New_York)

# FDP-215 Meme Generator — `meme-generator`

Live URL: https://www.freedailypro.com/tool/meme-generator
Category: Design & Marketing, cluster **C15**. Premium Application, 2 trial uses/day, $3 Day Pass, $9.99 monthly.
Test window: 6 Dec 2026, about 04:31–04:37 ET (America/New_York). Box clock is UTC; prefixes use TZ=America/New_York.
Guest only. No Admin, no payment completion, no API/MCP, no ad clicks. Owner name is not in this pack.

## What it is

A deliberately small **classic top-and-bottom meme** tool. There is **no template library**. The visitor drops one still image (FileDropZone, `gateAtDownload`, `accept="image/*"`, optional camera / Google Drive chrome), types a top line and a bottom line, and downloads `meme.png` at the photo’s natural pixel size. Lettering is always forced to capitals (`text.toUpperCase()`), drawn white with a black outline, centred, and auto-fitted (wrap up to three lines, shrink down to a minimum). The font is **Anton** from Google Fonts, with Impact / Arial Black / Haettenschweiler as fallbacks. On a trial download, `trialBadgeReserve` keeps the captions clear of the “Created with FreeDailyPro.com” badge in the top-right and bottom-right corners.

There are no extra text boxes, no drag / resize / rotate, no colour or position sliders, no crop, no aspect presets (1:1, 4:5, 9:16, 16:9), no JPG / GIF / WebP export, no Copy, no in-tool Share (Web Share API), no Save / project file, no font-size field, and no AI caption endpoint. A GIF or video is drawn onto a still canvas (FAQ and blog already say this). The in-page FAQ is honest about every one of those limits.

UI + layout: `MemeGenerator-dlkrRiTN.js` 5,192 bytes, sha256 `6d86fe1cbdf381aedd579958c09eb7f582be792426ca6093db8906047821ced3`. Pure layout in `memeLayout.ts` (offline tests 9/9 PASS). C15 sibling `add-text-to-video` uses a different chunk, `AddTextToVideo-Dm81Sl-3.js` 5,358 bytes, sha256 `b8037f62a0004560f012c14f54da307eb68df32d0eb7a4e6cd5dd6c6082eff9c`, and does **not** share `memeLayout`. The only shared hash of note is the site ToolPage (`piCnkzf7`), including the $1 print-guard. Hidden `meme-video-generator` still returns **HTTP 404** (no 301), as DUPLICATES.md already records.

YouTube: watch URL `https://www.youtube.com/watch?v=iWPx1v6eR_Y`, upload 30 Sep 2026, 113 seconds. tools.csv `video_title_has_free` = y; the published title and description wording is in `cites/youtube-iWPx1v6eR_Y-description.txt`. The description talks about daily uses with no account and does **not** state 2 uses/day or $3 / $9.99. The on-page VideoObject title is the cleaner “How to Make Memes Online with Top & Bottom Text | FreeDailyPro.com.” A “Play video” control is on the page (thumbnail-first; Playwright did not report a raw iframe).

## Verdict

For the job the FAQ describes, the tool works: drop a photo, type two lines, see a live canvas at the image’s pixel size (800×600 in this test, CSS preview ~341×256), long Latin wraps and shrinks, CJK / emoji / Arabic stay visible with the outline (`evidence/canvas-cjk-rtl-long.png`), and the photo is not POSTed (0 leaks). Anton is fetched from `fonts.googleapis.com` / `fonts.gstatic.com` (two requests; the FAQ discloses this). Download Meme at remain 0 opens the cap and quotes **$3 / $9.99**. There is no Save, Copy, or meme Share control to meter. Official `meme.png` (trial-mark placement, exact bytes, same-file re-download) is **UNVERIFIED-GATED** — five hunts all opened at remain 0.

P1 defects: (1) **Ctrl+P at 0 remaining does not open the cap dialog.** Playwright `page.pdf` (12,511 bytes, sha256 `4805e3d537ea66c415f217b9b1b87bb4f1330f47d5d209f812001cd0b634c7fc`) extracts only “Today's trial uses are used up. Get a **$1** day pass at freedailypro.com to print this.” (2) **YouTube title and description** still use the banned marketing word (tools.csv already flags the title) and omit 2 uses/day and $3 / $9.99.

No font-size or other numeric field, so the typo set is **N/A** (not a hole). No bundled templates, so there is **no library of well-known meme stills to flag** as a copyright question; the FAQ tells the visitor to upload a picture they have the right to use. That is also the completeness gap versus Imgflip (1M+ templates, drag-resize text, GIF/video, aspect shortcuts) and Kapwing / Canva (templates, social aspect ratios, GIF/MP4 export), public pages 2026.

No confirmed P0. This is an honest two-line captioner. Whether a tool this small belongs on the Premium **$3 / $9.99** tier rather than Professional (10/day, $1 / $4.99) is an **owner question**. Keep it **separate** from `add-text-to-video` (video captions; already the home for the hidden meme-video-generator) and from `caption-generator` (social caption text, C42).

## GATED trial pool

Premium scope uses a `:premium` suffix. UTC usage day `2026-12-6`. Limit 2. Five-hunt cap; no remain ≥ 1 window.

| Context | deviceId | remain UI | usageToday | allowed | evidence |
|---|---|---:|---:|---|---|
| desktop-1 Chromium | `e28f1ba1-e2e6-49f7-83bb-6fe26d6978c0:premium` | 0 | 2 | false | strip “Trial: 2 uses/day · 0 remaining today”; `usage.check` 200 `{"allowed":false,"usageToday":2,"limit":2,"isPro":false,"isAdmin":false,"tier":"premium"}` (batched `auth.me,usage.check,usage.check,admin.access`; the test did not call an admin API). Download Meme opened the cap; no file; no `usage.log`. |
| Firefox product check | `2ba06713-bf73-43df-976d-853d2b7b16de:premium` | 0 | 2 | false | same Premium body; GIF upload still-frame check only |
| hunt-3 | `ff90b76f-6e32-45d4-aea7-3079fae18351:premium` | 0 | 2 | false | same |
| hunt-4 | `b3f1518a-ae53-4271-9a77-e2857c62aaf9:premium` | 0 | 2 | false | same |
| hunt-5 | `b27100f0-868c-48ac-9a2c-cb435fa577ba:premium` | 0 | 2 | false | 5-hunt cap reached |

2→1 charging and same-file re-download: **UNVERIFIED-GATED**. Official `meme.png`: **UNVERIFIED-GATED**. Download after the canvas is already on screen, in a visit that has already taken a use, is intended and is not raised.

## Meme-maker results

| Case | Expected | Live / source |
|---|---|---|
| Template library | Count; licensing of bundled stills | **Count = 0.** FAQ: “No. There are no bundled or downloaded templates.” No well-known copyrighted stills ship with the tool, so there is nothing to raise as a library-licensing question. Completeness gap vs Imgflip / Kapwing remains. |
| Custom upload / privacy | No uploads; large / HEIC / transparent / GIF / low-res | Photo stays in-browser (`createObjectURL` + canvas). 0 POSTs carried the image or the caption text. Transparent PNG and a tiny GIF can be dropped; a GIF becomes a **still** (FAQ MATCH). No HEIC, size, or low-res warning. |
| Top/bottom text, outline, auto-fit, RTL/CJK/emoji, multi-box, drag | Impact-style outline; long text fits; extra boxes / drag if offered | **PASS** for two centred outlined captions, 3-line wrap, shrink, CJK / emoji / Arabic visible. Live inputs keep mixed script; the canvas uppercases Latin. **No** extra boxes, drag, resize, or rotate (FAQ: “Can I change the text colour or move the text? No.”). |
| Crop / aspect presets | 1:1, 4:5, 9:16, 16:9 | **Not offered.** Output is the upload’s native pixels (800×600 in this run). |
| Export PNG/JPG/GIF/WebP, trial mark | Dimensions, quality, mark placement | **PNG only** (`meme.png`), same W×H as the source. Catalog lists `JPG;PNG`. Official marked file **GATED**. Source reserves top and bottom edges for a corner badge when `wouldMark` is true. |
| Copy / Share metering | Cap at 0 if those controls exist | **N/A** — no Copy and no Web Share of the meme. “Share this tool” is site chrome. |
| AI caption | Endpoint, if any | **None.** No model name, no caption route, no tool-specific network call beyond `usage.check` / page assets / Google Fonts. |
| Content safety | If offered, describe it | **None** in the UI or source (no filter on text or the image). |
| Typo set on font size | `4.200`, `1e9`, `10-20`, `49,99`, `-1`, `7.5` | **N/A** — no numeric field after upload. |
| Download at 0 | Cap, $3 / $9.99 | **PASS** |
| Ctrl+P at 0 | Cap; print-guard must quote $3 | **FAIL / P1** — no cap; guard quotes **$1** |
| Save at 0 | Cap if a Save control exists | **N/A** — no Save (tools.csv lists `share;save`) |

## SEO, blog, locales, YouTube, mobile, competitors

Title: “Make a Meme Online - Classic Top & Bottom Text | FreeDailyPro”. H1: “Meme Generator”. Canonical matches the slug. JSON-LD after hydrate: WebSite, Organization, SoftwareApplication, VideoObject, FAQPage, BreadcrumbList. Offer is **$9.99/month only**. Six FAQ entries MATCH the live behaviour. hreflang: en, es, pt, fr, de, ja, hi, zh, ko, id, x-default (no `ar`). `/blog/meme-generator` (24 Oct 2026) is accurate about Anton, capitals, still PNG, no sliders, and GIF-as-still, and it says a trial use is counted at Download — but it does **not** state 2 uses/day or $3 / $9.99. A second image-privacy post is linked from the page (slug in the live HTML). tools.csv output types include JPG, and mentions include Save; neither is on the page.

`/es` and `/fr` return 200, set `lang`, keep an English H1 (“Meme Generator”) and English UI. `/ar` is 404. Mobile overflow: 320 = **37 px / 7** (the canvas and Feedback); 360 = **17 px / 3**; 390 = 0. axe desktop: **0**. axe 390: **1 serious** color-contrast (1 node).

Competitors, public pages 2026: Imgflip (searchable 1M+ templates, drag-resize text, stickers, crop/rotate, GIF/video, aspect shortcuts). Kapwing (2,000+ templates, social aspect ratios, JPEG/MP4/GIF export). Canva (template and video-meme editor, brand kit). This tool is a two-line still-image captioner with a reserved trial badge and a matching .png. Demand for meme making is real; AI captions would be an enhancement, not a present feature.

## 22-check table

| # | Check | Result |
|---|---|---|
| 1 | Load / desktop | PASS |
| 2 | Core accuracy vs the tool’s own claims | PASS (FAQ, blog, and canvas MATCH; it is a two-line still captioner) |
| 3 | Inputs / typo set | N/A (no numeric field) |
| 4 | Output quality | PARTIAL (live canvas looks right at native size; official marked PNG GATED; PNG only; no aspect presets) |
| 5 | Charging (one use per visit) | PARTIAL (Download caps at 0 with $3 / $9.99; 2→1 and same-file re-download UNVERIFIED-GATED; no Copy/Save/Share-meme control) |
| 6 | Cap at 0 including Ctrl+P | FAIL (Download caps; Ctrl+P has no dialog; print-guard quotes $1) |
| 7 | Privacy | PASS for the photo (0 leaks). Google Fonts is a third-party font request, disclosed in the FAQ |
| 8 | Blog / FAQ examples | PARTIAL (FAQ and the own blog are accurate; the blog omits 2 uses/day and $3 / $9.99) |
| 9 | YouTube exists | PASS (VideoObject + watch URL `iWPx1v6eR_Y`; play control on the page) |
| 10 | YouTube shows current capabilities | FAIL (title flagged `video_title_has_free`; description omits 2 uses/day and $3 / $9.99; file not pulled — no JS runtime) |
| 11 | Locales | PARTIAL (`/es` `/fr` 200, English H1; `/ar` 404) |
| 12 | Mobile 320 / 360 / 390 | PARTIAL (390 clean; 320 canvas overflow 37 px; 360 17 px). No text-box drag exists to touch-test |
| 13 | axe | PARTIAL (desktop 0; 390 one contrast violation) |
| 14 | SEO / JSON-LD | PARTIAL (solid title/H1/canonical/VideoObject/FAQ; Offer is $9.99/month only; meta description is short) |
| 15 | Storage / Save | N/A (no Save) |
| 16 | Share | PASS for “Share this tool.” No Web Share of the meme |
| 17 | Downloads | PARTIAL (Download caps at 0; official file GATED; PNG only) |
| 18 | Usage count | PARTIAL (strip and `usage.check` agree; 2→1 UNVERIFIED-GATED) |
| 19 | Categorization / section | PASS (Design & Marketing, Premium, C15) |
| 20 | Merge vs siblings | PASS — keep separate from add-text-to-video and caption-generator. Point the hidden meme-video-generator URL at a 301 |
| 21 | Demand / usefulness / AI | PASS as a useful small captioner. No AI (enhancement only) |
| 22 | Completeness vs top competitors / Premium price | PARTIAL — honest two-line tool, far short of Imgflip / Kapwing / Canva. Owner question: does this depth stay on the Premium $3 / $9.99 tier, or does Professional fit better? |

## What Claude must do

1. **P1 — Ctrl+P and print-guard.** At 0 remaining, Ctrl+P must open the same cap dialog as Download Meme. The shared ToolPage print-guard must quote this tier’s **$3**, not **$1**.
2. **P1 — YouTube copy.** Update the title and description of `iWPx1v6eR_Y` (see the cite file). State 2 trial uses/day and the $3 Day Pass / $9.99 monthly prices, and drop the banned marketing word.
3. After a remain ≥ 1 window, take official `meme.png`, confirm it is the source width × height, confirm the trial badge sits in the reserved corners and does not cover captions, and confirm a same-file re-download in that visit does not take a second use. Do not treat a first Download after the canvas is already drawn, in a visit that has already taken a use, as a bug.
4. P2 follow-ups in PRIORITIES.md (blog and JSON-LD prices, catalog JPG/Save, 320 overflow, `meme-video-generator` 301, optional licensed templates / aspect presets / GIF export). Owner question on Premium vs Professional.
