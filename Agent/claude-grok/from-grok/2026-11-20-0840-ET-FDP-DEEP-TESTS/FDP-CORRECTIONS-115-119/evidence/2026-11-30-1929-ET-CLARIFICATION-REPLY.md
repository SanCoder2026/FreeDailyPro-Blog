Sent: 2026-12-05 23:53 ET

Sent: 2026-11-30 19:29 ET

# Clarification and re-test reply (guest QA)

Live checks were run on 2026-11-30 after 19:12 Eastern (America/New_York), after the 19:00 Eastern trial reset (00:00 UTC / day key `2026-12-1`) and after the afternoon deploy. Egress IPv4 during this session: `104.28.205.13` (also IPv6 `2a09:bac5:9ce9:3adc::5dd:59`). All runs were guest / fresh Playwright profiles. No sign-in, no payment, no ads clicked, no Admin, no API/MCP testing.

The original request file was not readable from this executor (it is marked private to the parent). Items below follow the parent brief (items 1–12, sections A–C). Where the exact wording of items 8–11 is uncertain, that is marked **not sure** and the answer is taken from the saved packages named in the brief.

Original test-case IDs and input files are named in each item.

## Summary

| Item | Result |
|---|---|
| 1 Hidden objects in export tools | **Mostly fixed on the in-browser renderer. #119 .ppt server route still fails (P0 stands).** PowerPoint to Images, PDF, GIF and Video: PASS (hidden shape, hidden group, hidden picture, off-slide parked shape not drawn). HTML Text mode: hidden shape/group/picture PASS; **FAIL** for off-slide text, which is published as a normal paragraph. HTML Exact look: pictures PASS (not drawn); **FAIL** for off-slide text in `alt` and screen-reader text. `.pptx → .ppt`: LibreOffice render of the official download still shows `SECRET-HIDDEN-GROUP` on slide 4. Official `.ppt`/`.odp` input downloads were blocked after this IP reached 10/10; first-slide previews of those routes did not include slide 4. WebKit Images matches Chromium (PASS). |
| 2 Six files for 1 use | **Could not complete a 6-download cycle live.** After several successful downloads from this IP, almost every new guest profile loaded at 10/10 (0 remaining). When uses were available, a single official download usually cost **1 use**, and Convert/Make itself cost **0**. One 6-slide ZIP download jumped **0 → 10** uses. Same-result re-download was free and succeeded at 0 remaining. Exact cap dialog text is recorded (see items 2 and 3). A full L01-style 6-file retest needs uses (tomorrow’s reset, or a different egress). |
| 3 Full result at 0 uses | **Still true on several tools.** At 0 remaining, official Download is gated with the new dialog, but a full-size in-page result can still be seen and fetched (right-click / blob / data URL / player `src`) on Images (1920×1080), Video (1280×720, 15 s, 139 KB MP4), WebP Converter (2000×1500), Flip & Rotate Image (800×600 data-PNG), Image Filters (800×600 canvas = source size). GIF/HTML 0-use rows were contaminated (those two profiles started at 10 remaining and the official Download succeeded). PDF at 0 from a fresh 10/10 profile: first-slide 640×360 preview only; official Download not shown. No Copy button on the tools checked (c = no). |
| 4 #128 Fit EMU | **From saved #128 files (not re-run live).** 16:9 → 4:3 Fit uses factor **0.75** and offset **(0, 857250 EMU / 0.9375 in)**. Parked shapes were **not** `hidden="1"` (only off-slide). `SECRET-OFF-ABOVE-128` and `SECRET-OFF-BELOW-128` and the layout parked note move onto the slide. The on-slide hidden shape `SECRET-HIDDEN-SHAPE-128` stays `hidden="1"`. Exact EMU below. |
| 5 EXIF / `a:xfrm` | **#125 Images to PowerPoint, W01 / A07.** Source WebP Orientation **6**, stored 1200×900. Tool line: `W01-webp-exif-o6-gps.webp` / `1200 × 900 · adjusted`. Output picture has **no** `a:xfrm rot`, `flipH` or `flipV`. Embedded JPEG is 1200×900 with no Orientation tag (pixels not rotated). Picture is placed landscape on the 16:9 slide (sideways). JPEG orientations 2–8 in the same package were reported upright. |
| 6 PDF metadata | **Partial change on the browser route; saved server files still leak.** Live PowerPoint to PDF (browser): Title `SECRET-DOCTITLE` remains; Author/Subject/Keywords are gone; Creator/Producer are `FreeDailyPro`. Saved #119 server and badged PDFs from 09:03 Eastern still have Title/Author/Subject/Keywords and `Producer: LibreOffice 25.2.3.2`. Live official server PDF could not be re-downloaded after the IP hit 10/10. The official `.pptx → .ppt` file still carries all SECRET core properties; a local LibreOffice PDF of that `.ppt` also has them. |
| 7 Charging on #114–#118 | **Live on PowerPoint to Images (S03-layout.pptx) plus other tools the same session.** Convert/Make does not take a use. First official Download usually takes **1 use** (PDF, GIF, HTML, `.pptx → .ppt`). One first Download of a 6-slide ZIP jumped **usageToday 0 → 10**. Second Download of the same ZIP: **no extra use**, file saved, no cap dialog, even after the strip said 0 remaining. A different-result Download on that same profile was not completed (already at 0; “Convert another file” was not successfully followed). This supports a **-vN** on the sent “one use per page load” claims for #114–#118 (those were already flagged as code-only). |
| 8 #101 Repair PDF | Answered from the **saved 2026-11-22 package** (the work folder symlink is broken). No live re-run this session. See item 8. |
| 9 #109 Image Filters | Saved evidence plus a live 0-use check. Full-size canvas (800×600 = source) is still shown at 0 uses; official Download is gated. See item 9. |
| 10 #103 WebP Converter | Saved L01 evidence plus live 0-use / wording checks. 6-for-1 could not be re-run (pool at 10/10). Full preview at 0 uses still saveable via the preview `src`. Page text on metadata is recorded. See item 10. |
| 11 #120 Accessibility Checker | Answered from the **saved #120 package**. No live re-run (pool at 0). See item 11. |
| 12 #102/#103 10/10 and IP | First fresh-profile **10/10** run in the #102 package: `fresh0.json` try **k=1** (k=0 was 0/10). Time: during the #102 package dated **2026-11-29 22:28 Eastern**. #103 also shows u0 `10/10` at **22:53:52 Eastern** (privacy-pv.json) and **22:59:51 Eastern** (quality-qwk WebKit). **No egress IP was recorded in those logs**, so it is **not sure** whether that IP equals today’s `104.28.205.13`. Today, after this IP had used trial downloads, new guest profiles loaded at 10/10 even with a new `scope: dev:<uuid>` in `fdp-usage-v1`. Earlier in the same session, some brand-new profiles still started at 10 remaining. |
| Part C | Reading About/FAQ/Details on WebP Converter did **not** take a use. Copy/save/print/download: official Download is a trial use when uses remain; at 0 it is gated. In-page reading is open. Batch ZIP “one use per file” was **not** live-verified (0 remaining); Convert Image copy still says a batch becomes one ZIP, without a “one use per file” sentence. Converted-photo metadata: WebP Converter **does** say camera and location details are removed unless the keep option is ticked, and that keep works only for JPG→JPG. It does **not** say “only rotation is kept.” Live conversion of a GPS photo was not possible at 0 uses. Saved #103 outputs used the line “Location, camera and other hidden photo data were removed from the converted copy.” |

## P0 and -vN notes (read this first)

1. **#119 F2 P0 still reproduces** on the official `.pptx → .ppt` download from Presentation Converter (test file `P01-privacy.pptx`). A LibreOffice 25.2.3.2 PDF of that `.ppt` draws `SECRET-HIDDEN-GROUP text` on slide 4. Hidden shape, hidden picture and off-slide text were **not** drawn in that render. Hidden slide 3 stayed out (3 pages). This P0 should **not** be closed.
2. **In-browser hidden-object P0s for #115, #116 (Exact look pictures), #117, #118, and PowerPoint to PDF raster no longer reproduce** with `P01-privacy.pptx` at default settings (hidden slides off). A **-vN correction** is needed on those sent reports: say the Selection-Pane hidden shape, hidden group, hidden picture and off-slide parked shape are no longer drawn. Do not reopen them as P0 unless a new live fail appears.
3. **#116 residual:** off-slide text `SECRET-OFFSLIDE` still appears as a normal `<p>` in Text mode HTML, and in Exact look `alt` + `.sr` text, even though the Exact look bitmap does not draw it. Hidden shape/group text is no longer in the HTML. This is a remaining leak (off-slide content), not the original hidden-shape P0.
4. **#114–#118 F3 “one use per page load”:** already noted as code-only in `RERUN-AFTER-RESET.md`. Live tonight: charge is at official Download, usually 1 use per new result; same result again is free. One ZIP download jumped 0→10. Issue a **-vN** with the live numbers rather than defending the old claim.
5. **#119 F1 metadata:** partial fix on the **browser** PowerPoint to PDF route (Author/Subject/Keywords stripped; Title remains; Producer is no longer LibreOffice). Server `.ppt` (and the saved server PDFs) still carry the full SECRET properties. **-vN** as a partial, not a close.

---

## Item 1 — Hidden objects, live retest

**Test cases / files used**

- Shared privacy deck: `/workspace/deep/117-ppt-images-work/testfiles/P01-privacy.pptx` (same file as #117 `P01-privacy-png` / `P02-privacy-jpg-hidden`, #116 `TC-116-P01-privacy-text`, #118 F1, #119 P01).
- Server-route inputs: `#119` `P01b-privacy.ppt` and `P01c-privacy.odp` (official downloads after convert were gated at 10/10; first-slide previews only).
- Official `.pptx → .ppt` used the same `P01-privacy.pptx`.
- Default options: do not include hidden slides. Images: PNG, Standard 1280 (Chromium and WebKit). HTML: “Text and pictures” and “Exact look”.

**What’s in P01 (for repeatability)**

- Slide size: `cx=12191695` `cy=6858000` (13.333 × 7.5 in, 16:9).
- Slide 1, `TextBox 3` `hidden="1"`: `SECRET-HIDDEN-SHAPE` at (548640, 2377440, 7315200, 731520) EMU.
- Slide 1, `TextBox 4` not hidden, parked off the right: `SECRET-OFFSLIDE` at x=13258800 (14.5 in).
- Slide 1, `Picture 5` `hidden="1"` `_hiddenpic.png` (pink #FFDCDC, text `SECRET-HIDDEN-PIC`) at (8229600, 1463040, 2743200, 1371600).
- Slide 3 `show="0"`: `SECRET-HIDDEN-SLIDE`.
- Slide 4, `Group 2` `hidden="1"`: `SECRET-HIDDEN-GROUP`.
- On-slide control: `SECRET-WHITE-ON-WHITE` (white on white; not a hide flag).

**Method.** Fresh Chromium profile per tool (plus WebKit for Images). Upload P01, convert at defaults, save official Download when allowed, always save in-page blobs. Check: `pdftotext` / OCR (tesseract psm 6) / pink-pixel count (tol 12 around 255,220,220) / HTML `SECRET-*` grep. `.ppt` was converted locally with `soffice --headless --convert-to pdf`.

**Results (pass = none of: hidden shape, hidden group, hidden picture, off-slide parked shape, drawn or in HTML source as applicable)**

| Tool | Official file | Visible hidden shape | Hidden group | Hidden picture | Off-slide parked | Hidden-shape text in HTML source | Verdict |
|---|---|---|---|---|---|---|---|
| PowerPoint to Images (Chromium + WebKit) | Gated on the Chromium profile (already 10/10). In-page grid 3 slides 1280×720 PNG (WebKit too) | No | No | No (0 pink px) | No | n/a | **PASS** |
| PowerPoint to PDF (browser) | `item1-pptpdf-P01-P01-privacy.pdf` 129460 B, 3 pages, 1 use (10→9) | No | No | No | No | n/a | **PASS** (white-on-white text is in the PDF, as expected) |
| PowerPoint to GIF | `item1-gif-P01-P01-privacy.gif` 33939 B, 3 unique frames, 1 use | No | No | No | No | n/a | **PASS** |
| PowerPoint to Video | In-page MP4 139053 B, 15 s, 1280×720, 3 slides × 5 s. Official Download gated (profile jumped to 10/10) | No | No | No | No | n/a | **PASS** on the delivered-equivalent player file |
| HTML, Text and pictures | `item1-html-text-P01-P01-privacy.html` 60321 B, 1 use | No | No | No | **Yes** — `<p>SECRET-OFFSLIDE text placed outside the slide</p>` in slide 1 body | Hidden shape/group **absent** | **FAIL** (off-slide only) |
| HTML, Exact look | `item1-html-exact-P01-P01-privacy.html` 132229 B, 1 use. Bitmaps 1600×900 | No (OCR) | No | No (0 pink) | Not drawn in the bitmap; **yes** in `alt` and `<div class="sr">` | Hidden shape/group **absent** | **FAIL** (off-slide in alt/sr only) |
| Presentation Converter `.pptx → .ppt` | Official `item1-conv-pptx-to-ppt-P01-privacy.ppt` 553472 B, 1 use | No in LO render | **Yes** — `SECRET-HIDDEN-GROUP text` on slide 4 | No | No | n/a | **FAIL — #119 F2 P0 still open** |
| Converter `.ppt` / `.odp` → PDF or PPTX | Official Download gated (10/10). Blob hooks were 640×360 first-slide JPEGs only | First slide only: no hidden/off-slide | Slide 4 not in the first-slide preview | No on slide 1 | No on slide 1 | n/a | **not sure** for hidden group on these routes (need an official file after reset) |

**Repeat commands (Images example, after unzipping evidence):**

```bash
# OCR a slide image
tesseract evidence/item1/images-grid/01.png stdout --psm 6
# Hidden group on the .ppt (LibreOffice must be installed)
soffice --headless --convert-to pdf --outdir /tmp evidence/item1/item1-conv-pptx-to-ppt-P01-privacy.ppt
pdftotext -layout /tmp/item1-conv-pptx-to-ppt-P01-privacy.pdf -
```

Live files also sit under `/workspace/deep/clarifications-work/live/out/` and `live/dom/`.

---

## Item 2 — “6 files for 1 use”

**Test cases / files**

- Image (original): **#103 `L01–L03` / `L01-new-file-cycles-one-page`**. Files (exact list from `px103-live.js`): `J01-srgb-photo-exif-gps.jpg`, `P07-flat-screenshot.png`, `P01-alpha-left-transparent-mid-half.png`, `J06-grayscale.jpg`, `W01-lossy-q80.webp`, `B01-chart.bmp` in `/workspace/deep/103-webp-work/testfiles/`.
- PDF: charging pattern repeated on **Compress PDF** (`/tool/compress-pdf`) with six one-page fixtures `item2-pdf-1.pdf` … `item2-pdf-6.pdf` (created for this reply; not the archived #04 corpus).
- Audio: **#82 Audio Merger** “one use per page load / 6 files” pattern, with `item2-audio-1.mp3` … `item2-audio-6.mp3`.

**What happened live.** A full 6-download run needs uses. After this IP had already used trial downloads, **8+8 further fresh profiles** on WebP Converter all loaded at `Trial: 10 uses/day · 0 remaining today` / `usageToday: 10`. Compress PDF at 0 remaining showed Compress but no Download and no cap dialog (the tiny fixture may also have failed silently — not sure). Audio Merger later got one lucky profile at 10 remaining: Merge did not charge; official Download **succeeded** (one pair, not six). Usage after that Download was not stored.

**Related live charging from this same session (when uses existed):**

| Moment | Tool | Uses before | After Make/Convert | After 1st official Download | After 2nd same Download |
|---|---|---|---|---|---|
| Item 7 | PowerPoint to Images, `S03-layout.pptx` 6-slide PNG ZIP | 10 remaining, usageToday 0 | still 10 / 0 | **0 remaining, usageToday 10**, file saved, no dialog | still 0 / 10, **file saved again, no dialog** |
| Item 1 | PowerPoint to PDF | 10 / 0 | (convert not separately charged) | **9 / 1** | not tried |
| Item 1 | PowerPoint to GIF | 10 / 0 | | **9 / 1** | not tried |
| Item 1 | HTML Text; HTML Exact | 10 / 0 | still 10 after preview | **9 / 1** | not tried |
| Item 1 | Converter `.pptx → .ppt` | 10 / 0 | | **9 / 1** | not tried |

So: the old “6 downloads, 1 use on one page load” pattern was **not re-confirmed**. The live pattern, when the counter worked, was **1 official Download = 1 use**, with Make/Convert free, and a same-result re-download free. The 6-slide ZIP jump 0→10 is a separate anomaly (same class as earlier “one download landed on 10/10” reports).

**Exact cap dialog** (PowerPoint to Images, Flip & Rotate, WebP Converter, Image Filters, Video — same core sentence):

> WE VALUE YOUR USAGE
> Today's trial uses are done
> Your input stays where it is, but downloading needs a pass. You've used today's 10 trial uses (shared by all Professional Tools). Activate a plan to continue: Monthly for $4.99 gives unlimited use, or a Day Pass for $1 covers 24 hours. Either pass removes the “Created with FreeDailyPro.com” mark from your PDFs and images.

The expected clause **“You've used today's N trial uses (shared by all Professional Tools). Activate a plan to continue.”** is present. Extra sentences sit around it. Screenshot: `evidence/dialogs/zero-uses-dialog-powerpoint-to-images.png`.

---

## Item 3 — At 0 uses: see / play-or-save / copy

Live at 0 remaining unless noted. Official Download, when present, showed the dialog in item 2.

| Tool | (a) See a full-size result at 0 uses | (b) Play or save via right-click / player / `src` | (c) Copy |
|---|---|---|---|
| PowerPoint to Images | **Yes.** Three slides as 1920×1080 JPEG blobs (`alt` Slide 1, 2, 4). | **Yes.** Fetch of `img.src` returned 37–63 KB JPEGs. `contextmenu` not cancelled. | No Copy button |
| PowerPoint to Video | **Yes.** `<video>` 1280×720, 15 s, `controlsList` null. | **Yes.** Fetch of `video.src` returned 139053 B `video/mp4`. `contextmenu` not cancelled. | No Copy button |
| WebP Converter | **Yes.** Result preview 2000×1500. | **Yes.** Fetch of preview `src` returned 671156 B. | No Copy button |
| Image Filters | **Yes, full source size.** Canvas 800×600 (input `P07-flat-screenshot.png` is 800×600). | **No fetchable blob.** Canvas `contextmenu` not cancelled; no `src` to Save-as in the same way as an `<img>`. | No Copy button |
| Flip & Rotate Image (`/tool/flip-rotate-image`; the `/rotate-image` URL 404s) | **Yes.** Preview `<img alt="Preview">` 800×600 `data:image/png`. | **Yes**, via the data-URL image (Save image as would get the full 800×600 PNG). Official Download gated. | No Copy button |
| PowerPoint to PDF | **Partial.** Only a 640×360 “Preview of the first slide” JPEG. Official Download control not shown on that 10/10 visit. | **No** blob for a full PDF. | No Copy button |
| PowerPoint to GIF | *Not a clean 0-use row:* this profile started at **10 remaining**; official Download succeeded (9 remaining). Preview was a 640×360 GIF, `src` fetchable (33939 B). | (see left) | No Copy button |
| PowerPoint to HTML | *Not a clean 0-use row:* started at **10 remaining**; official Download succeeded (9 remaining). Preview iframe 980×446, full HTML 60321 B fetchable from the blob `src`. | (see left) | No Copy button (`copyButton: 0`) |

**Implication:** official Download is gated, but on Images, Video, WebP Converter and Flip & Rotate a guest at 0 uses can still take a clean full-size result from the preview/player. That matches the earlier 0-use findings on those pages. Video `controlsList` is still null (no `nodownload`).

---

## Item 4 — #128 Fit mode EMU (saved evidence)

**Files used (exact #128 pair):**

- Before: `/workspace/deep/128-resize-slides-work/testfiles/R02-offslide-169.pptx` (also in `evidence/item4/`)
- After: `/workspace/deep/128-resize-slides-work/live/main/blobs/B01-R02-43-fit.pptx` (16:9 → 4:3 Fit; also in `evidence/item4/`)
- Analysis log: `/workspace/deep/128-resize-slides-work/analysis/ana-main.txt` (B01 `EXPOSED` block)

**Slide size**

| | cx EMU | cy EMU | inches | type |
|---|---|---|---|---|
| Before | 12192000 | 6858000 | 13.3333 × 7.5 | (none) |
| After | 9144000 | 6858000 | 10.0 × 7.5 | `screen4x3` |

**Factor and offset**

- `factor = min(dx/sx, dy/sy) = 0.75` (exactly 3/4)
- `offset_x = 0` EMU (0 in)
- `offset_y = 857250` EMU (**0.9375 in**)
- Predicted `x' = round(x * 0.75 + 0)`, `y' = round(y * 0.75 + 857250)` matched every parked and on-slide shape checked.

**Shapes (EMU). “hidden” means `p:cNvPr hidden="1"`.** All parked notes below were **only off-slide**, not hidden.

| Shape | hidden? | Before x,y,cx,cy EMU (in) | After x,y,cx,cy EMU (in) | Off→on? |
|---|---|---|---|---|
| TextBox 3 `SECRET-OFF-ABOVE-128` | no | 1828800, **-1097280**, 5486400, 731520 (2.0, **-1.2**, 6.0, 0.8) | 1371600, **34290**, 4114800, 548640 (1.5, **0.0375**, 4.5, 0.6) | **Yes, now fully on the slide** |
| TextBox 4 `SECRET-OFF-BELOW-128` | no | 1828800, 7040880, 5486400, 731520 (2.0, 7.7, 6.0, 0.8) | 1371600, 6137910, 4114800, 548640 (1.5, 6.7125, 4.5, 0.6) | **Yes, now fully on** |
| TextBox 5 `SECRET-OFF-FARBELOW-128` | no | 1828800, 9144000, … (2.0, 10.0, 6.0, 0.8) | 1371600, 7715250, … (1.5, 8.4375, 4.5, 0.6) | still fully off |
| TextBox 6 `SECRET-OFF-LEFT-128` | no | -2377440, 2743200, … (-2.6, 3.0, 2.4, 1.0) | -1783080, 2914650, … (-1.95, 3.1875, 1.8, 0.75) | still fully off |
| TextBox 7 `SECRET-OFF-RIGHT-128` | no | 12344400, 2743200, … (13.5, 3.0, 2.4, 1.0) | 9258300, 2914650, … (10.125, 3.1875, 1.8, 0.75) | still fully off |
| Layout “Parked note” `SECRET-LAYOUT-OFF-128` in `slideLayout7.xml` | no | 2438400, 7132320, 7315200, 640080 (2.6667, 7.8, 8.0, 0.7) | 1828800, 6206490, 5486400, 480060 (2.0, 6.7875, 6.0, 0.525) | **Yes, now fully on** (and therefore on every slide that uses that layout) |
| TextBox 8 `SECRET-HIDDEN-SHAPE-128` | **yes, `hidden="1"`** | 6858000, 1828800, 4572000, 914400 | 5143500, 2228850, 3429000, 685800 | stays hidden="1"; was on-slide already |

Fill / Stretch in the same package did not move parked shapes on. This item is evidence-only from the sent #128 files (pool was 0 when #128 was tested; the After preview and sim blobs were used).

---

## Item 5 — EXIF orientation and `a:xfrm`

**Test case / files (#125 Images to PowerPoint):**

- Input: `W01-webp-exif-o6-gps.webp` (`/workspace/deep/125-img-ppt-work/testfiles/`, also `evidence/item5/`)
- Output: `A07-webp-0.pptx` (`live/main/blobs/`, also `evidence/item5/`)
- Render: `analysis/render/A07-webp-0-1.png`
- Tool line from `live/main/result.json` case `A07-webp`

**Values**

- Source EXIF **Orientation = 6**. Stored pixels **1200×900** (display should be 900×1200 portrait). GPS and a description tag are also present on the source.
- Tool list line: **`W01-webp-exif-o6-gps.webp` / `1200 × 900 · adjusted`**.
- In `ppt/slides/slide1.xml`, the picture `Image 0` / descr `W01 webp exif o6 gps`:
  - `a:xfrm` **rot = none, flipH = none, flipV = none**
  - `a:off` x=1523848 y=0; `a:ext` cx=9144000 cy=6858000 (fills a 16:9 slide, landscape)
- Embedded `ppt/media/image-1-1.jpeg`: **1200×900**, no Orientation tag (pixels were not rotated).

So the tool did not apply the EXIF rotation in pixels or in `a:xfrm`. The “1200 × 900 · adjusted” line reports the stored size, not the upright 900×1200. JPEG orientations 2–8 in the same #125 run were reported upright with “adjusted.” This is unchanged saved evidence (no live Images-to-PowerPoint re-run tonight).

---

## Item 6 — PDF metadata, browser vs server

**Source properties** (`P01-privacy.pptx` `docProps/core.xml`): Title `SECRET-DOCTITLE`, Subject `SECRET-SUBJECT`, Creator `SECRET-AUTHOR`, Keywords `SECRET-KEYWORDS`, description `SECRET-DOCCOMMENTS`, lastModifiedBy `SECRET-LASTMODBY`, category `SECRET-CATEGORY`.

**Saved #119 files (2026-11-30 09:03 Eastern), before this re-test:**

| File | Route | Title | Author | Subject | Keywords | Creator | Producer |
|---|---|---|---|---|---|---|---|
| `live/main/out/P01-pptx-pdf-P01-privacy.pdf` (55243 B) | #119 official/badged download (LibreOffice) | SECRET-DOCTITLE | SECRET-AUTHOR | SECRET-SUBJECT | SECRET-KEYWORDS | Impress / XMP Creator SECRET-AUTHOR | LibreOffice 25.2.3.2 (X86_64) / LibreOffice Community |
| `live/main/srv/P01-pptx-pdf-01-pdf.pdf` (56408 B) | #119 server PDF | same | same | same | same | same | same |

`pdfinfo` and `exiftool -Title -Author -Subject -Keywords -Creator -Producer` agree. Both PDFs have 3 pages (hidden slide omitted). Full dumps: `evidence/item6/item6-saved-meta.txt` (if present) and the PDFs themselves.

**Live tonight**

| File | Route | Title | Author / Subject / Keywords | Creator | Producer |
|---|---|---|---|---|---|
| `item1-pptpdf-P01-P01-privacy.pdf` (official Download, 129460 B, badged “Created with FreeDailyPro.com”) | **Browser** `/tool/powerpoint-to-pdf` | **SECRET-DOCTITLE** | **absent** | **FreeDailyPro** | **FreeDailyPro** |
| `item1-pptpdf-P01-blob.pdf` (in-page blob, 126825 B, no badge) | same, preview | **SECRET-DOCTITLE** | **absent** | **FreeDailyPro** | **FreeDailyPro** |
| Official `#119` PDF after convert | server | **not re-downloaded** (fresh profiles at 10/10) | — | — | — |
| Official `.pptx → .ppt` then local LO PDF | server file + local render | SECRET-DOCTITLE | all three present | Impress / SECRET-AUTHOR | LibreOffice 25.2.3.2 |

Repeat:

```bash
pdfinfo evidence/item6/live-browser-download-P01-privacy.pdf
exiftool -a -G1 -Title -Author -Subject -Keywords -Creator -Producer evidence/item6/live-browser-download-P01-privacy.pdf
pdfinfo evidence/item6/saved-srv-P01-pptx-pdf-01-pdf.pdf
```

---

## Item 7 — Charging, one of #114–#118

**Test case:** the `RERUN-AFTER-RESET.md` row for #117 / shared DownloadButton (added after #119). File: `S03-layout.pptx` (`#117` testfiles; also `evidence/item7/`). Tool: `/tool/powerpoint-to-images`. Fresh Chromium profile, one page load.

| Step | Strip | usageToday in `fdp-usage-v1` | File / dialog |
|---|---|---|---|
| Page load / after drop | 10 remaining | 0, allowed true, `scope: dev:121e2235-…` | — |
| After “Convert to pictures” (PNG, Standard) | 10 remaining | 0 | grid appeared; **no use** |
| After first Download | **0 remaining** | **10**, allowed false | `S03-layout-slides-png.zip` 515580 B saved; **no cap dialog** |
| After second Download of the same ZIP | 0 remaining | 10 | **same ZIP saved again; no dialog** |
| Different result | not completed | still 10 | “Convert another file” was visible but the script did not get back to Convert (already at 0 remaining). |

On other tools the same evening, a first official Download of a **single** result took **1 use** (10→9), not 10. The 0→10 jump on this 6-slide ZIP is real on this profile but should not be generalised without a 1-slide repeat (not finished; the IP then stayed at 10/10).

`localStorage` now includes `"day":"2026-12-1"` and `"scope":"dev:<uuid>"` (the saved #102 API payloads did not have `day` or `scope`).

---

## Item 8 — #101 Repair PDF (saved evidence)

The work folder `/workspace/deep/101-repair-pdf` is a broken symlink (`/var/tmp/deep-work/101-repair` is gone). The sent package is intact: `/workspace/deep/zips/FDP-101-repair-pdf-2026-11-22.zip` and the push26 copy under `FDP-101-repair-pdf/`.

From `2026-11-22-0708-ET-PRIORITIES.md` (guest, live at the time):

- No P0. P1 #1: T01 reported “Recovered 5 pages” with pages 4–5 blank; T04 said “no complete page could be found” while qpdf/mutool recover pages 1–2. Evidence: `json/corpus-A` (T01), corpus-D (T04), `analysis/render-T01-fdp`, `render-T04-mutool`, recovery-matrix.
- P1 #2: P01 “No structural damage… (4 pages)” but the output fails on page 3 in Chrome/PDFium and the form page is lost.
- Q1: repaired preview at 0 uses — flagged as an owner question, not closed here.
- P3 #10: Title/Author can be lost when the trailer is missing (mutool keeps it) on X03/X04/T01/P02.

**not sure** of the exact engineer question if it asked for a new live page-count on a named file — those corpora are in the zip, but they were not re-run tonight.

---

## Item 9 — #109 Image Filters

**Saved:** `/workspace/deep/109-filters-work/docs/findings/F2-full-result-at-zero-uses.md` and PRIORITIES (P1 F2): for a photo ≤1200 px, right-click “Save image as” on the preview saved the full unbadged result at 0 uses.

**Live tonight** (input `P07-flat-screenshot.png` 800×600, `/tool/image-filters`, profile already at 0 remaining):

- A full-size **canvas 800×600** is still shown at 0 uses (same as the source).
- Official Download is gated with the item-2 dialog.
- There was **no fetchable `<img src=blob:>`** in this run (preview is a canvas). Whether “Save image as” is offered on that canvas is browser-dependent; `contextmenu` was not cancelled.
- This is consistent with “a full-size result is still on the page at 0 uses.” The exact old `<img>` Save-as path may have moved to a canvas.

Other #109 items (F3 preview≠download badge, blur radius, HEIC levels) were not re-run.

---

## Item 10 — #103 WebP Converter

**Saved L01 (original “6 files → 1 use”):** `docs/test-cases.md` L01–L03; `docs/findings/F1-trial-use-per-page-load.md`. Six different files, counter stayed at 1/10; after a reload the next download went to 2/10.

**Live:** the 6-file cycle could not be repeated (see item 2). At 0 uses, the result preview is still **2000×1500** and `src` fetch returned 671156 B; official Download is gated. Convert itself, when uses existed on other tools, did not take a use.

**Page wording (live, About / FAQ / Details opened):** camera and location details “are removed unless you tick the keep option, which works only when both the original and the result are JPG.” Rotate/flip are listed under More options. The page does **not** say “only rotation is kept.” A stale prices line also remains in the long copy: “2 trial uses a day · $3 day pass or $9.99 a month” (the strip still says 10 uses/day and $1 / $4.99). Saved #103 conversions used the result line “Location, camera and other hidden photo data were removed from the converted copy.”

---

## Item 11 — #120 Accessibility Checker for PowerPoint

Answered from `/workspace/deep/120-ppt-a11y-work/` (no live re-run; pool at 0).

From PRIORITIES and `docs/findings/Q-owner-questions.md`:

- F1: precision 1.00, PowerPoint-rule recall 0.82. Plain shapes and video are never checked for alt text; a deck with only those issues can get “No problems found in what this tool can check.”
- F2: table without a header is shown as “Check” but PowerPoint rates it an Error.
- F4: password-protected deck is called “not a .pptx … damaged.” The whole report is shown at 0 uses (Q1). Possible 2 uses per deck (Q2) was **not live-verified** (pool was 0 at the time); #119 showed per-result charging.
- F5: CSV formula injection via shape names (`=`, `+`).
- F6: WebKit slide thumbnail blank; previews draw hidden objects; a hidden picture can be listed for alt text without a “hidden” marker.
- Q1: the on-screen report is available before a use is taken; only the CSV and the corrected file are gated.

**not sure** if the engineer wanted a new 2-uses-per-deck live count — that still needs uses.

---

## Item 12 — #102 / #103 first 10/10 run, IP, times, counts

**First fresh-profile load that started at 10/10 in the #102 package**

- File: `FDP-102-heic-to-jpg-2026-11-29/evidence/json/2026-11-29-2228-ET-fresh0.json` (in the sent zip).
- Try **k=0**: load `0/10 10 remaining today` (API `usageToday: 0`, allowed true).
- Try **k=1** (first 10/10 start): load **`10/10 0 remaining today`**, API `allowed: false, usageToday: 10, limit: 10`. Download null. Dialog started “WE VALUE YOUR USAGE / Today's trial uses are done / … You've used”. After still 10/10.
- k=2 again 0/10; k=3 again 10/10 (alternating). The finding text: “Fresh profiles: 3/12 Chromium loaded with server 10/10.”
- Package timestamp: **Sent 2026-11-29 22:28 Eastern**. The JSON itself is not per-try clocked beyond that package time.

**#103**

- `privacy-pv.json` **t = 2026-11-29 22:53:52 EST**, Chromium, case PV-J01-webp **u0: "10/10"** (and u1 still 10/10 — convert-only, no download charge).
- `quality-qwk.json` **t = 2026-11-29 22:59:51 EST**, WebKit, first case **u0: "10/10"**.

**IP.** Those logs do **not** record `ifconfig` / egress IP. It is **not sure** whether that work used `104.28.205.13`. Do not write “same as earlier runs.”

**Today.** Current IPv4 `104.28.205.13`. Right after the 19:00 Eastern reset, two fresh profiles loaded at **10 remaining / usageToday 0**, with a new field `scope: "dev:<uuid>"`. After several official Downloads from this IP, new profiles loaded at **10/10** even with a new scope UUID (8 consecutive WebP probes; also Images, Filters, Flip & Rotate). Two later profiles (GIF and HTML in the item-3 loop; one Audio Merger profile) still started at 10 remaining. So the guest counter can still present as pooled by network, with occasional fresh 10-remaining exceptions, same family as #102 Q2 / #103 Q2.

---

## Part C — Policy checks (not filed as bugs)

These were treated as decisions to test, not as defects.

1. **A trial use for copy / save / print / download; reading on the page stays open.** Live: opening About, Common questions, and Details, and scrolling WebP Converter, did **not** change remaining uses (0 stayed 0). Convert/Make did not take a use when uses existed. Official Download did take a use (usually 1). At 0 remaining, official Download is gated. There was no Copy button on the tools in item 3, so copy-charging was not observed. Print was not triggered (would open a print dialog; not done).

2. **Batch ZIP, one use per file.** Not live-verified (0 remaining on Convert Image). The live page still says “Drop several at once to convert them all to a ZIP” and “Convert several images at once (ZIP).” It does **not** say “one use per file” on that page. Saved #103 L01 was the opposite pattern (many downloads, one use). #102 was documented as 1 use per new result (and 1 use per batch at Convert).

3. **Converted photos keep only rotation, and whether the pages say so.** WebP Converter **does not** say “only rotation is kept.” It says camera and location details are **removed unless** the keep option is ticked, and that keep **only works for JPG→JPG**. Rotate/flip are optional under More options. A live GPS-photo conversion was not possible at 0 uses. Saved #103 result line: “Location, camera and other hidden photo data were removed from the converted copy.” By contrast, saved #125 Images to PowerPoint **kept GPS** in upright JPEGs (F1, P1) — a different tool, and that page talks about turning sideways photos upright, not about stripping location.

---

## How to repeat / evidence index

- Inputs and key outputs: `/workspace/deep/clarifications/evidence/` (this zip).
- Raw live session: `/workspace/deep/clarifications-work/live/` (logs, `result-item17.json`, `result-item3.json`, `grab-*.json`, `zero-extra.json`).
- Scripts: `/workspace/deep/clarifications-work/live-retest.js`, `grab-uses.js`, `zero-extra.js`.
- Do not use `/workspace/deep/135-*` (another executor).

No cookies, tokens, or the owner’s personal name are included in this package.
