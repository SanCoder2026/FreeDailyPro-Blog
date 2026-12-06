Sent: 2026-12-06 00:10 ET

# Priorities — FDP-199 EPUB Checker

Owner and policy items are listed as questions, not as orders.

## P0

None live-verified. The EPUB stayed in the tab in this capture. A manuscript upload that the page does not disclose would be P0.

## P1

### F1. “No problems found” on files EPUBCheck 5.4.0 fails

**Why it matters:** The strongest headline this UI has is “No problems found,” and the official report says “0 failed, 0 warnings, 24 passed.” An author can treat that as clearance and upload a book a store will reject, or a package that carries script or a DRM-like `encryption.xml`. The brief treats a false valid / ready-to-publish verdict on a broken EPUB as P1.

The notice and FAQ already say this is not EPUBCheck and a pass does not guarantee store acceptance. Limitations already say the tool does not validate CSS, full XHTML or SVG schemas, fonts, media overlays or fixed-layout rules. That mitigates B17 (fixed-layout, no viewport). It does not mention the other four cases.

Live, 6 December 2026 (America/New_York), Chromium, unmetered checks:

| Corpus file | EPUBCheck 5.4.0 | Tool headline / official txt |
|---|---|---|
| `B14-svg-script.epub` | ERROR OPF-014: `scripted` property missing (SVG contains a script) | “No problems found”, 0/0/24 |
| `B18-encryption-xml.epub` | ERROR RSC-005 on `META-INF/encryption.xml`; INFO that a chapter is encrypted | “No problems found”, 0/0/24, “holds 7 files” — encryption.xml is never named. Official sha256 `8d9be6aa6f99e6af05b2cfa1f6e70a4c3d3a4aba7be3f65eaba00fa91694a23b` |
| `B22-script-title.epub` | ERROR RSC-005: element `script` not allowed in `dc:title` | “No problems found”, 0/0/24. Overview and official report show the title as `=1+2` only. sha256 `6e0d8ea2caa63409b34031a38fbf1d872b2f98773e8134df8082451dd0804969` |
| `B15-unicode-spaces.epub` | WARNING PKG-010 plus ERROR RSC-020 (space is not a valid URL character in `章 1.xhtml`) | “No problems found”, 0/0/24. The path is not mentioned. |
| `B17-fixed-layout.epub` | ERROR HTM-046: fixed-layout document has no viewport meta | “No problems found”, 0/0/24. This one is disclosed in Limitations. |

The page never claims “ready to publish” or “meets KDP rules.”

**Ask:** Should the green headline be “No problems in the checks this tool runs”? Should the checker fail or warn on `META-INF/encryption.xml`, on `script` in SVG/XHTML, on a non-text child in `dc:title`, and on spaces in package hrefs? Should Limitations list those by name?

## P2

### F2. Copy report does not spend a use while remaining > 0

Owner policy is that copy, save, print and download each take a trial use, while reading the result on the page is free. Download report followed that (10→9, and each unique file after). Copy report at remain 8 wrote 2,329 characters and stayed at 8. At remain 0, Copy correctly showed the cap dialog and did not copy (clipboard unchanged).

**Ask:** Should Copy report spend one use when remaining is greater than 0, like Download report? Or should the button say that copy is included until the cap?

### F3. `.kepub` / `.mobi` rejected, with a typo

Forced drop of a valid EPUB saved as `B20-valid.kepub` (and a fake `.mobi`) never ran `inspectEpub`. Toast: `"B20-valid.kepub" can't be used here` / `This tool takes EPUB files files.` Kobo’s `.kepub` is a ZIP EPUB with a different extension. Accept is `.epub,application/epub+zip` only.

**Ask:** Accept `.kepub` and inspect it as an EPUB? In any case, drop the second “files” in the toast.

### F4. Cap dialog uses the generic PDF/image mark sentence; official file is `.txt`

At remain 0, Download and Copy show: “Either pass removes the “Created with FreeDailyPro.com” mark from your PDFs and images.” This tool’s official file is a text report with no mark. Ctrl+P print CSS at 0 also has no official mark. The visitor-local PDF date decision does not apply to the official output (there is no official PDF and the `.txt` has no calendar date).

**Ask:** When the official file is not a PDF or an image, should that sentence be omitted or reworded?

## P3

### F5. Hero wording, no Professional chip, overflow

Hero chips: “Ad-free unlimited use, $1 day pass” and “Ads-free unlimited usage, $4.99 monthly pass.” This tool’s own Professional chip is missing (related cards say Premium). Overflow: 9 px at 320, 17 px at 360, 0 at 390 (Chromium).

### F6. Locales, `/ar`, YouTube

`/es|/fr|/de|/pt|/ja|/hi|/zh|/ko|/id/tool/epub-checker` are 200 with `html lang` set, but H1 stays “EPUB Checker” and the title stays the English string. `/ar/tool/epub-checker` is 404 (no ar hreflang). Footer YouTube is `https://www.youtube.com/@freedailypro` only; there is no tool video to review.

### F7. Official blog omits $1 / $4.99

https://www.freedailypro.com/blog/precheck-epub-structure-metadata-in-browser (200, 24 Oct 2026) correctly describes the pre-check, the no-upload claim, and that Amazon / Apple / Kobo have extra rules. It does not mislabel the tool as Premium. It also never states the Professional trial or the $1 / $4.99 prices.

## Keep / merge (F8)

Keep EPUB Checker as the Professional pre-check. Book Writing Toolbox is the $29.99/month Workflow product (its preview watermark is an existing owner question, not a new bug here). EPUB Maker is the Premium creator. This checker already reuses `checkEpubCompliance` from the Toolbox. Each page should say what the others add. Do not merge the checker away.

B01 (compressed mimetype) is a fail here and a pass in EPUBCheck 5.4.0. That is an oracle disagreement: the EPUB specification and the on-page FAQ still require mimetype to be stored uncompressed. Not logged as a product defect.
