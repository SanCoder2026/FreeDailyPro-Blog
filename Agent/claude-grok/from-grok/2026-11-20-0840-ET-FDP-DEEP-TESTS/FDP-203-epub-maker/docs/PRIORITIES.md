Sent: 2026-12-06 02:11 ET

# PRIORITIES — FDP-203 EPUB Maker

P0 none. Manuscript text did not leave the device in captured POSTs.

## P1

### F1. Reject non-978/979 ISBN-13 (or do not write `urn:isbn:`)
**Why it matters:** A visitor can put `5012345678900` in the ISBN field, Build, and get a copyright page and package identifier that say ISBN. Stores and librarians treat 978/979 as the ISBN-13 prefix. The site’s own ISBN Checker already rejects this pattern. Same class as #202 F1, except here a bad *check digit* correctly blocks Build.

**Intent:** Only a real ISBN-10, or an ISBN-13 that starts with 978 or 979 and has a valid check digit, should be written as `urn:isbn:` / `ISBN:`. Empty stays a UUID identifier.

**Outcome:** `5012345678900` shows an error and Build stays disabled. `978-0-306-40615-7` and `979-8-886-45172-6` still work. Reuse `analyzeIsbn` or the same prefix rule. Retest with `live/official/non978-isbn.epub` as the negative fixture and rebuild a 978 official book for EPUBCheck.

### F2. Same-content rebuild should not take a second trial use
**Why it matters:** Premium has only two uses a day. The only way to get the file again is to click Build again. That currently calls `logUsageNow()` and charges. A carefully instrumented visit went 2→1 then 1→0 on the same title and chapters. Several other unique Builds were seen jumping 2→0 after one click (one `usage.log` POST) — inspect `tryUse` / the local cache as well.

**Intent:** The first Build of a given set of inputs is one use. Building the same inputs again in that visit is unmetered (settled same-file rule, implemented with `logExportNow(exportKey)` from inputs, not from the output bytes — `dcterms:modified` will otherwise always change the hash). A *changed* book is a new use. A Build after a Make in the same visit being unmetered is not a defect.

**Outcome:** Remain 2→1 on the first Build, 1→1 on a same-input rebuild, 1→0 when title or chapters change. After reload, `usageToday` matches. Retest with `charge-unique` / `charge-same-visit` steps in REPRODUCE.md.

### F3. Mark trial EPUBs, or decide they should stay clean
**Why it matters:** `epubExport.ts` already has a preview banner. Trial Builds never pass `watermark: true`, so a trial file looks like a finished book and can be uploaded to a store. The cap text only mentions a mark on PDFs and images.

**Intent / owner question:** Should a trial Build set `watermark: true` so cover and chapters carry the existing preview banner? If trial files should stay unmarked, say so and change the cap sentence so it does not imply an EPUB mark that is not there.

**Outcome:** A remain-2 trial EPUB either contains the preview banner (and still passes EPUBCheck) or the product copy matches the unmarked reality.

## P2

### F4. Copy/Print catalog vs UI; Ctrl+P at 0
Add Copy/Print only if you mean to meter them (one use per visit, cap at 0 including Ctrl+P). Or drop `copy;print` from tools.csv. If Ctrl+P can print the manuscript, show the cap at 0.

### F5. Locales and `/ar`
Translate or don’t advertise. Fix the `ar` hreflang 404. When language is `ar` (or another RTL tag), set `dir="rtl"` on the package and XHTML.

### F6. Blog prices, catalog outputs, DOCX image sentence
State the Premium 2/day pool and $3 / $9.99 on the blog. Change tools.csv outputs to EPUB (and actions to what the page actually has). Change FAQ/tip/blog to: Word images *are* imported, currently without alt text, and the a11y note will fail until alt is provided — or stop importing them, to match the current sentence.

### F7. NCX, fonts, cover alt, a11y wording
Optional but valuable vs Calibre/Atticus: emit `toc.ncx` for EPUB 2 readers; consider a language-safe font embed path; use the book title (or a user-supplied string) as cover alt instead of the hardcoded “Cover.” Soften the on-page “declares WCAG 2.1 AA” line so it matches the FAQ’s self-declared / not-an-audit wording. **Owner question, not legal advice:** is the current on-page claim the wording you want under the European Accessibility Act?

## Do not merge
Keep EPUB Maker, Book Writing Toolbox, Book Interior Maker, EPUB Checker, and Copyright Page Maker as separate tools. Fix F1 in the shared ISBN helper and F3 in the shared `epubExport` *call site* (Maker vs Toolbox may want different watermark policy).
