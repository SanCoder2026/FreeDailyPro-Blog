Sent: 2026-12-06 07:04 ET

Sent: 2026-12-06 07:02 ET (America/New_York)

# REPORT — #232 Social Media Asset Formatter

## Intent
Test the live tool at `/tool/social-media-formatter` as a Professional C42 product: verify the tier, whether Format/Generate is unmetered at 0 (as on #231), whether downloads are gated, and whether the 14 platform sizes match official Help. The test brief also asked for Unicode “fonts,” invisible line-break characters, and caption-length counters (X 280, LinkedIn 3000, Instagram 2200, Threads 500). Those are **not what this page is**.

## Why the scope changed
The live H1 is “Social Media Asset Formatter.” The title and meta describe an image resizer: one upload, crops for Instagram, Facebook, X, LinkedIn, Pinterest, TikTok and YouTube, then PNG or a ZIP. There is no text box, no Mathematical Alphanumeric Symbols, and `textUtils` from #231 is not loaded. The catalog and TEST-ORDER agree. The Unicode / character-limit work belongs on **Fancy Font Generator** (`/tool/fancy-font-generator`, #274) and the C42 caption/hashtag tools. That is an owner question about the brief, not a defect of this page. This report tests the image product thoroughly and marks the text checks N/A.

## Outcomes
- Live tier is **Professional**: “Trial: 10 uses/day · 0 remaining today”, cap dialog $1 / $4.99, `usage.check` professional / limit 10. JSON-LD Offer is only $4.99.
- **Client-side canvas.** Generate does not upload the photo. FileDropZone uses `gateAtDownload`. Privacy badges are honest for local files. “Open from Google Drive” was not used (would need a Google sign-in; not entered).
- **Generate is unmetered at 0**, same pattern as #231, and more serious here: 14 full-resolution previews appear and toast “Generated 14 sizes.” Download and ZIP are gated correctly (no file, no extra success toast). The blog says each run counts toward the 10 daily uses — that does not match the live meter. On-screen `<img>` blobs can be saved from the browser.
- Most preset pixels match official Help or published “loads fastest / recommended” figures (see official/platform-sizes.md). Gaps: no safe-zone overlays (the blog already warns), X Post 1600×900 is a convention, YouTube 6 MB / safe area not disclosed, no IG landscape or 3:4.
- Cross-tool (a) cited. (b) cited; $1 is correct on this Professional page.
- P0: none.

## Live tier
| Signal | Result |
|---|---|
| TEST-ORDER / tools.csv | Professional Tool; image in, ZIP out; gated:file-job |
| Trial strip | 10 uses/day, 0 remaining today |
| Cap dialog (Download / ZIP) | $1 day pass, $4.99/month, 10 trial uses |
| `usage.check` | allowed false, usageToday 10, limit 10, tier professional |
| JSON-LD Offer | 4.99 USD / month only |

Product device: `ef989494-e10c-4728-b747-262b514033bd`. Hunt 5/5 remain 0: `1b6e9bcd-…`, `d0f13f49-…`, `13fb31b6-…`, `04683300-…`, `96c4f120-…`.

## What it does
14 presets (all selected by default), 9-point crop focus, per-size “Edit crop,” Generate, individual PNG download, ZIP (`{key}.png`). `resizeCover` draws a “cover” fit on a canvas of exactly `w×h` and encodes `image/png`. Always PNG; no quality, DPI, or color-profile controls. Small sources are upscaled with no warning on the page (the blog documents this). Focus arrows have a `title` (the point name) but no visible text label.

## Official size check (2026-12-06)
Full table: official/platform-sizes.md. Short version:
- **Match:** IG 1080×1080 and 1080×1350 (Help: 1080 wide, aspect 1.91:1–3:4 — https://help.instagram.com/1631821640426723); Story/Reel 1080×1920 as a 9:16 frame; Facebook Cover 851×315 as the Help “loads fastest” JPG size (https://www.facebook.com/help/125379114252045); X Header 1500×500; LinkedIn Banner 1584×396 (https://www.linkedin.com/help/linkedin/answer/a549049); YouTube banner 2560×1440 recommended and thumb 1280×720 (https://support.google.com/youtube/answer/10456525).
- **Gaps / P2:** X Post 1600×900 not a published pixel size (2:1–3:4 range); YouTube 6 MB and safe area omitted; Facebook display 820×312 and overlap omitted; no IG 1080×566 or 1080×1440; no Threads or profile-photo presets; no safe-zone overlays.

Output pixels themselves are exact by construction (`canvas.width/height = target`). Official downloaded files UNVERIFIED-GATED.

## Charging (Professional 10/day)
- Upload: not metered (`gateAtDownload`). Remain stayed 0, no dialog.
- Generate: no `logUsageNow`. At 0 it still produced 14 sizes and a success toast (P1). Firefox did the same.
- Individual Download and ZIP: `downloadBlob` gated. Cap dialog correct; no file; no “downloaded” toast. The leftover Generate toast was already on screen, then cleared.
- Same-visit re-download: UNVERIFIED-GATED (no remaining use in 5 hunts).
- Print: (a)/(b); guard price $1 is correct here.
- Blog vs live: blog says each run counts as a use; live meters only the download.

## Privacy
Canvas in the browser. Network on upload/generate: `usage.check`, funnel, insight — not the image bytes, not an AI API. Details/Privacy accordion is missing on the tool page (P2). Drive / camera entry points exist; Drive was not signed into.

## SEO / blog / video / locales
- Title, H1, canonical, hreflang, OG present. SoftwareApplication Offer only $4.99. VideoObject `wGC6PHLbfug`, uploadDate 2026-08-22 vs YouTube 2026-09-24, name differs. One FAQ (accurate about per-size crops). No Limitations/Privacy accordion.
- Blog `/blog/social-media-formatter` is accurate on the 14 presets, focus, PNG-only, upscaling, missing safe zones, and “confirm current platform guidance.” It is wrong on “each run counts” toward 10/day. No banned-word hits.
- YouTube downloaded and frame-reviewed (155s). Flags: `video_title_has_free`, `description_has_free`, `title_card_has_free`, `end_card_has_free`; no 10/day or $1/$4.99 in the description. Mid-video UI matches. Do not quote the title, title card, or end card.
- `/es`: lang=es, product copy English. Overflow at 320/360. Desktop axe 0 serious.

## Completeness vs Canva, Buffer / Hootsuite, Adobe Express
Those products combine size presets with brand kits, captions, and scheduling. This page is a focused local batch cropper with a useful per-size recrop. It is closer to a serious first step than to a composer. YayText / LingoJam are the wrong competitors for this URL; they apply to Fancy Font Generator.

## Duplicates / merge (C42)
Not a duplicate of #231 Hashtag Generator or Caption Generator (no shared `textUtils`). Closest siblings: Resize & Crop (the blog already points there for a custom box), Marketplace Listing Photo Resizer, Image Splitter, Social Carousel Maker, thumbnail tools. Keep this as the “one photo, many official sizes” entry; do not merge it into the text tools. Owner question: should Fancy Font Generator be the next text-formatter brief, and should this slug be named more clearly as an image tool in internal briefs?

## AI demand
Low for a deterministic crop. A subject-aware “smart crop” would be the wow upgrade; the 9-point grid is honest but manual.

## Owner questions
1. The test brief described a Unicode / caption-limit formatter. Should that work be filed against Fancy Font Generator (#274) instead?
2. Is Generate-at-0 an intended preview, or should it follow the blog and owner policy (results count)?
3. Add safe-zone overlays and a JPG / size warning for the YouTube banner?

## The 22 checks

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Capability | PASS | 14 sizes generated in-browser at remain 0; downloads gated. |
| 2 | Completeness | PARTIAL | Solid preset set; missing safe zones, some official aspect options, JPG/size caps. |
| 3 | Ease of use | PASS | Drop, focus, select, generate, per-size recrop. |
| 4 | Layout | PASS | evidence/after-generate.png. |
| 5 | Payment process | PASS | Download cap dialog $1 / $4.99; Stripe not opened. |
| 6 | Information correct | PARTIAL | Core pixels mostly right; blog “each run counts” is wrong; some conventions and missing Help notes. |
| 7 | Indexing | PASS | HTTP 200, canonical, no noindex. |
| 8 | SEO | PARTIAL | Basics good; Offer missing $1; VideoObject drift; /es untranslated. |
| 9 | Blog | PARTIAL | Accurate on crops and caveats; wrong on the trial meter. |
| 10 | YouTube exists | PASS | Embed `wGC6PHLbfug`. |
| 11 | FAQ / guide | PARTIAL | One accurate FAQ; no Details/Privacy accordion. |
| 12 | Video accuracy | PARTIAL | UI matches; title/description/end-card flags; no prices. |
| 13 | Storage | PASS | Local only for the guest file path. |
| 14 | Sharing | N/A | Share-this-tool chrome; nothing posted. |
| 15 | Downloads | PARTIAL | Gated correctly at 0; official files UNVERIFIED-GATED. Previews are full-res. |
| 16 | Usage count | FAIL | Generate unmetered at 0; blog disagrees; Download gated correctly. |
| 17 | Categorization | PASS | Design & Marketing, C42. |
| 18 | Site section | PASS | Home > Design & Marketing. |
| 19 | AI need / demand | PARTIAL | Crop-to-size demand is real; no AI here, and none is claimed. |
| 20 | Merge? | PARTIAL | Keep vs text tools. Adjacent to Resize & Crop; do not merge casually. |
| 21 | Remove? | PASS | Useful; do not remove. |
| 22 | Duplicates | PASS | Not a duplicate of #231 or Caption Generator. |

## Evidence index
- evidence/desktop-loaded.png, after-upload.png, after-generate.png, after-individual-download.png, after-zip-download.png, firefox-generate.png, mobile-*.png, locale-es.png
- evidence/playwright-print-at0.pdf sha256 0758b2016d8174c16a3fa9d4e8f4c4ebb478722b1c1eb85e8977b3168062fe57
- evidence/px232-results.json, official/platform-sizes.md, analysis/js-hashes.md, cites/details-flags.json
- youtube/video-flags.json, contact-sheet.jpg, wGC6PHLbfug.mp4
- corpus/test-1600x1200.png
