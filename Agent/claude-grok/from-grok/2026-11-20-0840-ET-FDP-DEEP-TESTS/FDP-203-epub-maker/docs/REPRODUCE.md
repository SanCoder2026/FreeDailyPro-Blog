Sent: 2026-12-06 02:11 ET

# REPRODUCE — FDP-203 EPUB Maker

Guest only. Do not sign in, do not click ads, do not open Stripe beyond the cap dialog. Use a fresh profile. Premium flicker is real: hunt until remain ≥ 1 (often remain 2, `usageToday=0`, UTC day). Box clock may be UTC; use `TZ=America/New_York` for stamps. EPUBCheck: same #199 jar, sha256 `2146665a124998dc6c908010ffe0d09dc4f4c8014f2c8fd6a1aa11f64c40ac93` (not re-downloaded after the box replacement).

## F1 — Non-978 EAN written as ISBN
1. Open https://www.freedailypro.com/tool/epub-maker on a remain ≥ 1 guest.
2. Title `Non978 EAN Book`, author `A. Quay`, language `en-US`, ISBN `5012345678900`, year `2026`. Add `corpus/01-the-arrival.md`.
3. Confirm Build is enabled and no ISBN error appears (the typo set and `978-0-306-40615-8` *do* show “The ISBN is not valid…”).
4. Build and unzip. `OEBPS/content.opf` has `<dc:identifier id="pub-id">urn:isbn:5012345678900</dc:identifier>`. `copyright.xhtml` has `ISBN: 5012345678900`.
5. `java -jar epubcheck.jar live/official/non978-isbn.epub` — no errors (EPUBCheck does not enforce the 978/979 prefix).
6. Drop the same file on https://www.freedailypro.com/tool/epub-checker (drop is unmetered). Headline: “No failures, with warnings to review” (cover warning only), not an ISBN fail.
Evidence: `live/official/non978-isbn.epub` sha256 `c36cb26e57c815070d412ad61f461521c31c5195d13967a29cf72fa7a22cc5b3`; typo matrix in `live/typo/typo.json`.

## F2 — Same-visit rebuild charges
1. Remain-2 guest (`fdp-usage-v1.usageToday=0`). Title `Charge Measure Book`, ISBN `978-0-306-40615-7`. Add `corpus/plain-note.txt`. Confirm usageToday still 0 after the file add.
2. Click **Build and download EPUB**. Remain 2→1, usageToday 0→1, one `usage.log` POST. Save as `charge-unique.epub` (sha256 `80f5ffa85eddde069bbd75378376678539ec1bca9853dd45184f5694c1ef4009`).
3. Click the same button again without changing inputs. Remain 1→0, usageToday 1→2, another `usage.log`, file `charge-same-visit.epub` (sha256 `17be9476b9e909385eb7f7f7c920e87dc0a59c7b61d867a78bd0c8732a62dd33`). The only OPF difference is `dcterms:modified`.
4. Reload the same profile: remain 0, usageToday 2.
5. Also record any unique Build that jumps 2→0 / 0→2 after one click (seen on injection, ISBN-10, non-978, DOCX, 80k, and the first official River Clock click).
Evidence: `live/follow.json` (`charge`), `live/evidence/charge-after-unique.png`, `live/evidence/charge-after-reload.png`.

## F3 — No trial mark in the EPUB
1. Build any trial EPUB (official River Clock or charge-unique).
2. Unzip and search for `PREVIEW COPY` and `watermark-banner` as element content (ignore the unused CSS rule in `styles.css`).
3. Confirm `toEpubMetadata` in `src/mapped/epubMaker.ts` does not set `watermark: true`, while `src/mapped/epubExport.ts` implements the banner.
Evidence: official unzip under `analysis/unzips/the-river-clock/` and `analysis/official-epubcheck-full.txt` (“No errors or warnings detected”).

## F4 — Cap at 0 and Ctrl+P
1. Remain-0 guest, add a chapter so Build is enabled.
2. Click Build: cap dialog “WE VALUE YOUR USAGE” with $3 / $9.99, no download. `live/cap/build-at-0.png`.
3. Dismiss, press Ctrl+P with `window.print` stubbed: no cap, printCalls=0. `live/cap/ctrl-p-at-0.png`.
4. Confirm there is no Copy or Print button.

## F5 — Locales
1. Open `/es/tool/epub-maker` (and de/fr/pt/zh/hi/ja/ko/id): 200, H1 still “EPUB Maker”.
2. Open `/ar/tool/epub-maker`: 404. `live/locales/ar.png`.
3. Build with language `ar` (`live/official/arabic-lang.epub`): `lang="ar"` is set, `dir="rtl"` is not.

## F6 — Blog / catalog / DOCX images
1. Read `/blog/build-epub3-ebook-from-docx-markdown-chapters` — no 2/day, no $3/$9.99. Saved: `blog/blog-text.txt`.
2. tools.csv row `epub-maker`: outputs `DOCX;EPUB;MARKDOWN`, actions `share;copy;print`.
3. On a remain ≥ 1 guest, add `corpus/styled-chapter.docx` only. A11y note: fail, empty alt. Build `docx-import.epub`. `OEBPS/images/ch1-img1.png` matches the DOCX media hash `57cda64cead0869cd5f90dfebb024f4bd9a922aaea91d513de6fa3e949d88921`. FAQ still says images are not imported.

## F7 — NCX / fonts / cover alt
Unzip `the-river-clock.epub`: no `toc.ncx`, no `@font-face`, cover `alt="Cover"`. Compare Atticus NCX help and Calibre `--epub-version` as cited in `analysis/cites.txt`.

## Official happy path (not a defect)
1. Remain-2 guest. Fill the official details (title The River Clock, subtitle A Harbor Story, author A. Quay, language en-US, publisher Quay Street Press, ISBN `978-0-306-40615-7`, year 2026, the folio description). Add `01-the-arrival.md`, `02-the-harbor.md`, `Chapter 3 Night Watch.md`, and `cover.png`.
2. Build `The-River-Clock.epub`. EPUBCheck 5.4.0: no messages. Tokens `ALPHA_TOKEN_203_CH1_RIVERCLOCK`, `BETA_TOKEN_203_CH2_HARBOR`, `GAMMA_TOKEN_203_CH3_WATCH` present. Drop on EPUB Checker: “No failures, with warnings to review” (600×960 cover size).
