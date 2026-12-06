Sent: 2026-12-06 07:12 ET

# REPORT — #233 Social Post and Carousel Maker

Sent: 2026-12-06 07:10 ET (America/New_York)

Live URL: https://www.freedailypro.com/tool/social-carousel-maker
Live tier (verified): Premium. Strip: “2 trial uses a day · $3 day pass or $9.99 a month.” `usage.check` on the primary context: `tier: "premium"`, `limit: 2`, `usageToday: 2`, `allowed: false`, `remain: 0`, device `1b341b35-6199-4301-b2fc-43ff6307c885`. Matches TEST-ORDER (Premium, Design & Marketing, C42). JSON-LD Offer lists only $9.99 (P2).

## Intent

A guest should be able to design a short branded carousel (cover, content, list, quote, call-to-action), preview it at the official Instagram / LinkedIn sizes, and download a LinkedIn PDF or an Instagram PNG ZIP — and should feel moved to buy a $3 day pass or $9.99 month when the two daily trial uses are gone. Viewing the finished slides is supposed to count like Copy.

## What the live page actually is

This is a client-side slide designer, not an image splitter and not a caption formatter.

- Formats (live canvas sizes match `src/carousel.ts` `FORMATS`): Instagram/Facebook portrait 1080×1350, square 1080×1080, LinkedIn document carousel 1080×1350 (download as PDF), landscape link image 1200×628, Story/Reel cover 1080×1920 (layout pads 220 px top and bottom). official/platform-sizes.md.
- Six templates (bold, clean, dark, soft, colour band, photo background). Heading font: Sans / Serif / Modern / Classic (system stacks).
- BrandBar (“Load brand file”) applies Brand Kit colours and a logo. IDENTICAL BrandBar-CqBQs4X6.js to #225–#232 (SHA256 `29cc92931019bcedf4ddf38961f9b37a0f554bb42cfec91285624145058abd66`).
- Paste text to replace slides (blank lines or `---` ; first line is the heading; 20-slide cap). Add slide stops at 20 with toast “Twenty slides is the most a carousel holds.”
- Exports (all go through `useExportGate` then `downloadBlob`): PDF (LinkedIn), PNG ZIP (Instagram, optional caption.txt), This slide as PNG. PDF pages are JPEG rasters of the canvas (`embedJpg`, quality 0.92) at `[f.w, f.h]` typographic points — not embedded font programs. Limitations on the page already say “text in system fonts.”
- Preview is the same engine (`coverCanvas` / Book Cover Maker ops) at ppi 100, so a 1080×1350 format is a 1080×1350 canvas.
- Session key `fdp-carousel`. Overlay numeric field 0.1–0.85. No project-file Save/Open in the UI.

`coverCanvas-fKuAtITl.js` (SHA256 `8ad444d64c0436f6ec15d2e5cb1000dbbe2b22a91a6fd6c8960d8a7f36333c86`) is the Book Cover drawing engine, not #232 `resizeCover`. `printExport` is not on this page. `useExportGate-DHT3Xr26.js` is IDENTICAL to #229 (SHA256 `fbf64168e8c886f8d04e12a70c5644b9e1ba3a2a28be675b323bd6bf7b6b0ab8`). `ToolPage-ByJS9sYt.js` is IDENTICAL to #228–#232. SocialCarousel uses `jszip.min-CT0ZA6V1.js` (SHA256 `97b51b5e550301753af919b5342026a0c14757b2715e8b1dc68f39140f32af9b`), a different copy from #232’s `jszip.min-C-FLQHAz.js` (`ec8f9616a78e74b13467ac1a5739949669718111222f8b406f2f0492c6d554f7`). Wrapper `SocialCarousel-CX6sA8Ri.js` SHA256 `ac85ab20085c522cfa51125689371b15805648692dacf06d59f58b682d1d0483` is unique.

## GATED usage

Pool is at 0. Official downloads, trial-mark placement, one-use-per-visit and same-file re-download were not run.

Hunt (5 contexts, all remain 0, tier premium, limit 2):

| i | deviceId | remain |
|---|---|---|
| primary | 1b341b35-6199-4301-b2fc-43ff6307c885 | 0 |
| 0 | df55ddce-5e58-42b4-b3e6-ef46ee689522 | 0 |
| 1 | b1726c62-6779-42b1-9074-df8fb66770a9 | 0 |
| 2 | f2ea6fde-cfb0-428d-9692-b24e0959b93f | 0 |
| 3 | 5715736a-a61d-4f97-be72-d14e46ff0953 | 0 |
| 4 | 285a78a9-2cab-4204-9d85-e12ec11a09d8 | 0 |

Firefox preview context: `7b3c5b67-aa65-4c32-b362-57a0b0c0dc18` (also 0).

## Findings (P0 first)

No P0.

P1 — Preview at 0 exposes full-resolution output (Oct 30: viewing results counts). Default canvas is 1080×1350 at remain 0; `toDataURL` saved evidence/preview-at0-default.png (83,712 bytes). CSS is 434×543. Same pattern as #232. PDF/ZIP/PNG buttons correctly open the cap dialog and do not toast “Downloaded.” See FIXES #3.

P1 — Cross-tool (a) Ctrl+P at 0 and (b) print guard quotes $1 on a Premium page that must quote $3. See FIXES #1–#2.

P2 — Overlay typo set: `1e9` accepted then clamped to 0.85 (FIXES #4). /es untranslated; incomplete hreflang (FIXES #5). JSON-LD Offer is only $9.99 (FIXES #6). 9 px / 17 px overflow at 320 / 360; Add-slide inside `role="tablist"` fails axe on 390 (FIXES #7). No blog and no YouTube (FIXES #8).

What worked: format canvas sizes; 20-slide cap and paste-split cap (analysis/split-slides.json); long-text warning “the text is too long for the slide…”; Devanagari, CJK, emoji and Arabic rendered correctly on the canvas (evidence/preview-unicode.png sha256 e9cdb7effc8d66bb478cb55e56fb36f84fdc4acc4bbac70f701ef555977d1c21); XSS title is painted with `fillText`, no script dialog; BrandBar present; privacy claim matches the network trace (no slide or photo upload); FAQ/Details are accurate and honest (“does not post or schedule,” system fonts, platforms can change sizes); no banned-word flags in tool copy; desktop axe 0 violations; cap dialog prices are correct.

N/A (not filed as owner questions): image-split seamless panorama; typographic font-embedding in the PDF (raster JPEG pages); official IG Help slug re-fetch for the 20-slide cap (FAQ and add-slide both say 20, which matches the long-standing limit). LinkedIn document posts officially allow PDF up to 100 MB and 300 pages (https://www.linkedin.com/help/linkedin/answer/a518909, https://www.linkedin.com/help/linkedin/answer/a564109); the 20-slide cap is well under that. Testers did not upload a PDF to LinkedIn.

## Completeness, C42, Premium depth

Compared with Canva, PostNitro and aiCarousels this is thinner: six fixed templates, no AI slide writing, no scheduling or posting (the Details block already says so), system fonts, no animation. It does offer brand-colour handoff, paste-to-slides, fit warnings, five useful sizes, and the two exports people actually need (LinkedIn PDF, Instagram ZIP + caption.txt). That is a real product, and the Premium 2/day meter is a better fit than Professional 10/day because the output is a designed asset pack, not a one-click crop. Keep it Premium. AI slide drafting would increase demand; it is not required for the tool to be worth keeping.

C42 close: do not merge this with #232 Social Media Asset Formatter (photo crop/resize) or with image-splitter (tile one picture into equal strips). Keep social-carousel-maker as the slide designer. The existing C42 note (yt-thumbnail vs thumbnail-gen name collision; hashtag/caption “absorbable”) still stands and is not about this page.

## 22-check table

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Capability | PASS | Preview, formats, paste-split, 20-cap, warnings, Unicode, XSS-safe drawing all work. Downloads gated at 0. |
| 2 | Completeness | PARTIAL | Solid core vs a designer’s minimum set; thinner than Canva / PostNitro / aiCarousels (templates, no AI copy, no schedule). |
| 3 | Ease of use | PASS | Clear two-column flow, paste helper, facts line, warnings. |
| 4 | Layout attractiveness | PASS | Default bold template looks like a finished post (evidence/preview-at0-default.png). |
| 5 | Payment process | PARTIAL | Cap dialog quotes $3 / $9.99 and leads to a pass (testers stopped, no card). Print guard quotes $1 (P1, item b). |
| 6 | Information correct | PARTIAL | Sizes and IG 20 / LinkedIn PDF guidance are sound. LinkedIn 100 MB / 300-page official caps are not mentioned (tool already caps at 20). JSON-LD omits $3. |
| 7 | Indexing | PASS | 200, canonical, index. |
| 8 | SEO | PARTIAL | Title, meta, H1, canonical, OG, FAQPage JSON-LD are present. hreflang is only en/es; fr/de/pt/hi also 200; /ar 404. Offer missing $3. No VideoObject. |
| 9 | Blog | FAIL | https://www.freedailypro.com/blog/social-carousel-maker returns 404. |
| 10 | YouTube exists | FAIL | No embed, no VideoObject, catalog n. |
| 11 | FAQ and usage guide | PASS | Sizes, LinkedIn PDF, Instagram ZIP + 20 slides, brand colours, privacy. Details / Limitations / When not are accurate. |
| 12 | Video shows current capabilities | N/A | No video. |
| 13 | Storage | PARTIAL | sessionStorage `fdp-carousel` until the tab closes (matches the privacy line). No project-file Save/Open in the live UI. |
| 14 | Sharing | PARTIAL | “Share this tool” only. Carousel files go through the gated downloads. |
| 15 | Downloads | PARTIAL | PDF / ZIP / PNG correctly blocked at 0, no false “Downloaded” toast. Official files UNVERIFIED-GATED. Preview bitmap is a full-res bypass (P1). |
| 16 | Usage count | PARTIAL | Download buttons honor remain 0. Preview at 0 does not count and exposes full-res (P1). Ctrl+P is item (a). |
| 17 | Categorization in section | PASS | Design & Marketing. |
| 18 | Correct site section | PASS | Listed with Brand Kit and other design tools. |
| 19 | AI need and demand | PARTIAL | Manual paste is enough for a first version; AI slide drafting would raise demand to match PostNitro / aiCarousels. |
| 20 | Not full-featured — merge? | PASS (keep separate) | Complementary to #232 and image-splitter, not a duplicate. Close C42: keep this as the designer. |
| 21 | Not useful / no demand | PASS (keep) | Carousel posts are in demand; this does the job. |
| 22 | Duplicates | PASS (no merge) | See C42 close above. |

## Status

DONE
