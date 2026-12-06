Sent: 2026-12-06 02:37 ET

Sent: 2026-12-06 02:36 ET (America/New_York)

-v2 pack (first zip frozen).

# Test cases — FDP-204 Manuscript Formatter

Scripts: `scripts/px204.js`, `scripts/px204-follow.js`, `scripts/px204-import.js`, `scripts/px204-v2-follow.js`, `scripts/analyze-docx.py`. `NODE_PATH=/workspace/deep/tools-env/node_modules`, `TZ=America/New_York`.

| ID | Input | Steps | Expected |
|---|---|---|---|
| TC-TIER | Fresh guest | Read hero + `fdp-usage-v1` | Premium, limit 2, $3 / $9.99, scope `:premium` |
| TC-PREVIEW | `official-short.md`, contact block, Nearest 100 | Paste, fill, read preview (unmetered) | 2 chapters; tokens ALPHA/BRAVO_LINE/CHARLIE/DELTA/EPSILON_END; smart quotes; em dash; café; 陳偉; centered `#`; Words is the exact count; title page “about” uses the rounding rule |
| TC-HEAD | Byline Jordan Pike, legal name A. Quay | Preview page 2 | After a fix: `Pike / …`. Live today: `Quay / THE RIVER CLOCK / 2` |
| TC-INDENT | Chapter with two paragraphs | Preview / official DOCX | 0.5 in first-line indent on **both** paragraphs |
| TC-ROUND | 36-word import, Nearest 100 | Title page says | Must not floor to 100 |
| TC-CAP | Remain 0, valid form | Download; Ctrl+P | No file; cap dialog (live today: no dialog) |
| TC-IMPORT | `special-review-valid.docx` | Upload | Inserts kept, deletions dropped, tables dropped, visible/italic/bold/underline text kept; unmetered; no POSTs of the text |
| TC-IMPORT-NOTES | `special-review-notes.docx` | Upload | Same as TC-IMPORT, plus: comment text and footnote body must be kept or the tool must warn. Live today: both dropped; a bare `[1]` remains |
| TC-PAY | Guest, Quick Buy in the strip | Click, do not type or submit | Email prompt for the $3 Day Pass; no card yet |
| TC-DL | Remain ≥ 1 | Unique Download then same-file re-download | Unique charges 1; re-download uncharged and identical. **UNVERIFIED-GATED** on 6 Dec 2026 |
| TC-80K | `load-80k-204.md`, remain ≥ 1 | Upload + Download | Start and end tokens present; build completes. **UNVERIFIED-GATED** |
| TC-MARK | Official trial DOCX | Inspect headers | Trial mark present on a trial Download. Live JS never sets `watermark` |
| TC-WPP | `#mf-wpp` typo set 7.5, 0, -1, 1e3, 99999, abc, empty | Type / set values | Out-of-range is invalid (min 50 / max 600); estimator must not crash |
| TC-PRIVACY | Paste or import manuscript + contact | Record POSTs | No title, body, or contact tokens |
| TC-MOBILE | 320 / 360 / 390 | Open the form | Consent-style overflow count 0; download and fields usable |
| TC-LOCALE | `/es` `/de` `/fr` `/ja` | Open | html lang set; strip translated; title/H1 still English today; $3 / $9.99; `/ar` 404 |
| TC-SEO | View source | title, canonical, hreflang, JSON-LD | Canonical and FAQ JSON-LD present; hreflang incomplete today |
| TC-BLOG | `/blog/format-fiction-manuscript-shunn-docx` | Read | Matches DOCX-only live tool; no false EPUB/PDF export claim |
| TC-YT | Page + scroll | Look for an embed | None today |
