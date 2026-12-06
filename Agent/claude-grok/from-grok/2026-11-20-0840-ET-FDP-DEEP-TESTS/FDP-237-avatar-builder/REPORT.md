Sent: 2026-12-06 07:36 ET

# REPORT — #237 Avatar Builder

Sent: 2026-12-06 07:34 ET (America/New_York)

Live URL: https://www.freedailypro.com/tool/avatar-builder
Live tier (verified): Premium. Strip: “application · 2 trial uses a day · $3 day pass or $9.99 a month” and “Trial: 2 uses/day · 0 remaining today”. `usage.check` on the primary context: `tier: "premium"`, `limit: 2`, `usageToday: 2`, `allowed: false`, `remain: 0`, device `cfadaf8b-37c4-4aa1-9d74-c601b2b42601`. Matches TEST-ORDER. JSON-LD Offer lists only $9.99 (P2). Cap dialog quotes $3 / $9.99 correctly.

## Intent

A guest should assemble a simple cartoon profile face from fixed parts, without uploading a photo, and download a PNG or SVG for a forum, game server, or demo app — and should feel moved to buy a $3 day pass or $9.99 month when the two daily trial uses are gone. Viewing the finished face at full resolution should count like Download.

## What the live page actually is

A parametric, hand-drawn head (viewBox 200×200) with: Background (7 colors), Skin Tone (6), Face Shape (round, oval, square), Hair Style (5), Hair Color (7), Eyes (8), Mouth (8), and a Glasses checkbox. Randomize rolls the look only. Export: PNG or SVG at 256 / 512 / 1024 px, optional Circle crop and Transparent background. Filenames `avatar-{size}.png` and `avatar.svg`. No photo, no file input, no custom color picker, no body or clothing. Hair paths are scaled horizontally to the selected face shape (`HAIR_ANCHOR_BY_SHAPE`).

Preview is the live SVG in the DOM (`class="w-64 h-64"`, CSS 256×256). Download PNG clones that SVG, sets width/height, optionally drops the background rect and canvas-clips a circle, then `canvas.toBlob` → `allowDownload` → `downloadBlob` (trial badge). SVG goes through `buildAvatarSvg` and `markSvgText` when `wouldMarkSvg` is true. `allowDownload` keys a signature of format, size, options and parts; a repeat of the identical file is intended to be unmetered (`paidFor`); a different output calls `endToolSession` and takes another use.

No BrandBar, useExportGate, coverCanvas, or printExport. `ToolPage-ByJS9sYt.js` SHA256 `1f75e03060139395141377b7bd4f5148f521e2240e6e07b310f49a22dfe498ea` is IDENTICAL to #228–#236. Wrapper `AvatarBuilder-unhtQj3V.js` SHA256 `f4d55029d442b631256af142f9a4ee053af9e23883d961717c3d21a251e7c47d` is unique.

Typo set: N/A (Size is a select; no typable numeric field).

## GATED / remaining-use hunt

| i | deviceId | remain | notes |
|---|---|---|---|
| primary | cfadaf8b-37c4-4aa1-9d74-c601b2b42601 | 0 | Full vector preview + Download cap |
| 1 | 7cfe59f3-a342-4d3b-a63d-585a565840ff | 0 | |
| 2 | 9976180f-4763-4c6f-bfa6-125f909c8d11 | 0 | |
| 3 | 20c53a7a-0e6e-4b66-83d5-c419bb63568d | 0 | |
| 4 | 1dfe18fa-eca7-463c-a240-f2012d620214 | 0 | |
| 5 | 708e809b-33ea-4dac-bac1-9ee9221070fe | 0 | |

Firefox preview context: `a3fec04f-b781-4e6f-abcd-a730f3c607c9` (remain 0, 1024 raster from the on-page SVG). Official trial-mark and same-file re-download were not measured on a remaining use.

## Findings (P0 first)

No P0.

P1 — Preview at 0 exposes the complete SVG source. A 1024 raster of that markup is byte-identical to a simulated 1024 PNG export of the same face. Download PNG/SVG are correctly gated and do not toast under the cap. See FIXES #3.

P1 — Cross-tool (a) Ctrl+P at 0. Item (b) quotes $1 on this Premium page; it must quote $3. See FIXES #1–#2.

P2 — /es untranslated core UI; JSON-LD Offer omits $3 (blog states 2/day but omits the prices); 320/360 overflow; YouTube flags (`video_title_has_free`, `description_has_free`, `title_card_has_free`, `title_card_has_no_login`, `end_card_has_free`) and VideoObject name mismatch (uploadDate matches). See FIXES #4–#7.

What worked: part counts match the FAQ; Randomize does not change Size / Circle crop / Transparent background; simulated 256 / 512 / 1024 exports have the right pixel size; Circle crop and Transparent background produce alpha 0 at the corners; hair scales on oval and square (evidence/previews/grid-*-1024.png); Day Pass button opened an email prompt for a $3 pass (stopped there, no email or card entered); privacy claim matches the network log; desktop and 390 axe 0; mid-video UI matches; About / FAQ / Details have no banned-word flags.

## Merge, competitors, AI

Do not merge with Logo Maker (#229) or Brand Kit (#228). Those are wordmarks / palettes / brand sheets; this is a cartoon profile face. The on-page “Next: Sprite Sheet Generator & Splitter” handoff is sensible for animation, not a duplicate. No AI Studio avatar or headshot tool exists in the catalog; adding likeness generation here would contradict the FAQ (no photo, no AI). If that demand is worth serving, it should be a separate AI Studio product.

Compared with Avataaars, Picrew, DiceBear and Canva this is much thinner: head only, fixed swatches, one glasses style, no clothes, beard, hats or custom colors. The FAQ already says so. PNG/SVG plus circle/transparent is a clean starter, but the option depth is modest for a Premium 2/day, $3 / $9.99 application.

Owner questions: Does this depth justify Premium, or would Professional fit better? Should an AI likeness tool live in AI Studio rather than on this page?

## 22-check table

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Capability | PASS | Parts, Randomize, PNG/SVG sizes, circle and transparent (simulated) work. Preview-at-0 is a metering issue, not a capability miss. |
| 2 | Completeness | PARTIAL | Honest small kit; far thinner than Avataaars / Picrew / DiceBear / Canva. |
| 3 | Ease of use | PASS | Click parts or Randomize, set size, download. Export toggles are next to the buttons. |
| 4 | Layout attractiveness | PASS | Clear two-column layout; faces and hair line up on all three shapes. |
| 5 | Payment process | PARTIAL | Cap dialog quotes $3 / $9.99; Day Pass opened the email prompt (stopped, no card). Print guard quotes $1 (P1, item (b)). |
| 6 | Information correct | PARTIAL | FAQ/Details/blog match the controls and sizes. Blog and JSON-LD omit $3 / $9.99 (blog does state 2/day). |
| 7 | Indexing | PASS | 200, canonical, no noindex. |
| 8 | SEO | PARTIAL | Title, meta, H1, OG, FAQPage + VideoObject present. hreflang only en/es. Offer missing $3. VideoObject name mismatch. |
| 9 | Blog | PARTIAL | /blog/avatar-builder exists, matches the kit and 2/day; omits $3 / $9.99. |
| 10 | YouTube exists | PASS | `I4L9KC-9wZo` is embedded (131 s). |
| 11 | FAQ and usage guide | PASS | Not AI / no photo, full part list, formats, circle vs transparent, Randomize, commercial-use caveat. |
| 12 | Video shows current capabilities | PARTIAL | Mid-video matches. Flags and metadata issues: FIXES #7. |
| 13 | Storage | N/A | No project file; the face lives in the tab. |
| 14 | Sharing | PARTIAL | “Share this tool” only. |
| 15 | Downloads | PARTIAL | Download gated correctly at 0. Formats/sizes confirmed by a client-side simulation of the captured SVG. Official badged download was not taken (all hunts at 0). Preview at 0 is a full-res bypass (P1). |
| 16 | Usage count | PARTIAL | Download honors remain 0. Building and Randomize do not take a use. Preview at 0 is P1. Ctrl+P is item (a). |
| 17 | Categorization in section | PASS | Design & Marketing. |
| 18 | Correct site section | PASS | Listed with the other design tools. TEST-ORDER has no cluster id on this row. |
| 19 | AI need and demand | PARTIAL | This page is intentionally not AI. Likeness / AI avatars are a different product (AI Studio), not a reason to change this kit. |
| 20 | Not full-featured — merge? | PASS (keep separate) | Do not merge with #228, #229, or Sprite Sheet. See owner questions on tier and a possible AI Studio twin. |
| 21 | Not useful / no demand | PASS (keep) | No-photo profile faces are a real need. |
| 22 | Duplicates | PASS (no merge) | Only parametric avatar kit in the catalog. |

## Status

DONE
