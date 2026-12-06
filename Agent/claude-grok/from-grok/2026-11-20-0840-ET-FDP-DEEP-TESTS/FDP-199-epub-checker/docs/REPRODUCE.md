Sent: 2026-12-06 00:10 ET

# Reproduce — FDP-199 EPUB Checker

Environment: fresh Chromium profile, `timezoneId: America/New_York`, `serviceWorkers: 'block'`. Guest only. Page: https://www.freedailypro.com/tool/epub-checker. Corpus files are in `evidence/corpus/` of this package (also built by `scripts/note-corpus.txt` / the files under the work folder). Reference oracle: EPUBCheck 5.4.0 (`epubcheck.jar`) + OpenJDK 21.

Times below are America/New_York on 6 December 2026.

## F1. Green headline on files EPUBCheck fails

1. Open the tool (checking is unmetered even at 0 remaining).
2. Drop `B14-svg-script.epub`. Headline: “No problems found.” 0 failed, 0 warnings, 24 passed.
3. Check another file. Drop `B18-encryption-xml.epub`. Same headline. Overview “Files” is 7. Official report (if uses remain) is `B18-encryption-xml-epub-check.txt`, sha256 `8d9be6aa6f99e6af05b2cfa1f6e70a4c3d3a4aba7be3f65eaba00fa91694a23b`, still 0/0/24, no mention of `encryption.xml`.
4. Drop `B22-script-title.epub`. Headline “No problems found.” Title in the overview and in the official txt is `=1+2`. The script does not run.
5. Drop `B15-unicode-spaces.epub` and `B17-fixed-layout.epub`. Both “No problems found.”
6. Contrast: drop `V01-valid-epub3.epub` (EPUBCheck clean, tool “No problems found”) and `B09-unclosed-tag.epub` / `B10-nbsp-entity.epub` / `B08-no-nav.epub` (both sides fail).

`java -jar epubcheck.jar <file>` on the same corpus is summarized in `evidence/analysis/oracle-compare.json`.

## F2. Copy charging

1. With remain 8 or more, drop any EPUB that produces a report (for example V01 or B22).
2. Click Copy report. Clipboard receives the txt body. Remaining does not fall.
3. After remain is 0, click Copy report. Cap dialog: “You've used today's trial uses,” $1 and $4.99. Clipboard does not change. Screenshot: `evidence/screens/cap-copy-at-0.jpg`.

## F3. kepub / mobi toast

1. On the drop zone, send `B20-valid.kepub` (a copy of the valid EPUB 3 with a `.kepub` name) or `B21-fake.mobi`.
2. Toast: `"B20-valid.kepub" can't be used here` and `This tool takes EPUB files files.` No report is built. Screenshots in `evidence/screens/`.

## F4. Cap dialog and Ctrl+P at 0

1. At remain 0, drop `V01-valid-epub3.epub`. The report is still readable (“No problems found”).
2. Click Download report. No file. Dialog includes $1, $4.99, “shared by all Professional Tools,” and “Either pass removes the “Created with FreeDailyPro.com” mark from your PDFs and images.” Screenshot: `evidence/screens/cap-download-at-0.jpg`.
3. Print CSS (`emulateMedia('print')` or Ctrl+P): no official trial mark. `evidence/screens/ctrlp-print-css.jpg`.

## F5. Overflow

Viewport 320×740: `documentElement.scrollWidth - clientWidth` = 9. At 360 = 17. At 390 = 0. Screenshots: `evidence/screens/overflow-320-hero.jpg` and the matching 360 / 390 files.

## F6. Locales and /ar

1. `https://www.freedailypro.com/es/tool/epub-checker` (and fr, de, pt, ja, hi, zh, ko, id): 200, `html lang` set, H1 “EPUB Checker”, English title.
2. `https://www.freedailypro.com/ar/tool/epub-checker`: 404.

## F7. Blog prices

Open https://www.freedailypro.com/blog/precheck-epub-structure-metadata-in-browser. Confirm the pre-check / no-upload / store-extras wording, and the absence of $1 / $4.99 in the article body.

## Charging (Download and rapid skip)

1. With remain 10, drop `V01-valid-epub3.epub` (0 uses).
2. Download report once: 10→9, file `V01-valid-epub3-epub-check.txt` (2,341 B, sha256 `e07f5d27c7d764a9fe79af091bb123659e3126c8651036d8ede1123c0acb1336`).
3. Click Download report eight times quickly: remain stays 9.
4. Check another file, drop a different EPUB, Download report: remain falls by 1.
