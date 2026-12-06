Sent: 2026-12-06 00:10 ET

# Test cases — FDP-199 EPUB Checker

Reusable cases for a later rerun. Corpus files: `evidence/corpus/`. Oracle: EPUBCheck 5.4.0.

| ID | Input | Steps | Expected |
|---|---|---|---|
| TC01 | `V01-valid-epub3.epub` | Drop | “No problems found”, 0 fail 0 warn. EPUBCheck 0/0/0. Remain unchanged. |
| TC02 | `V02-valid-epub2.epub` | Drop | “No failures, with warnings to review.” Warning: EPUB 2 has no standard a11y metadata. EPUBCheck 0/0/0. |
| TC03 | `B01-mimetype-compressed.epub` | Drop | Fail: mimetype is compressed. (EPUBCheck 5.4.0 may still pass — spec requires stored uncompressed.) |
| TC04 | `B02-mimetype-not-first.epub` | Drop | Fail: mimetype is not first (`META-INF/container.xml` is first). |
| TC05 | `B03-missing-container.epub` / `B04-misnamed-container.epub` | Drop | Fail: `META-INF/container.xml` missing. Later checks skipped (warning). |
| TC06 | `B05-opf-missing-dc.epub` | Drop | 3 fails: title, language, unique identifier. |
| TC07 | `B06-missing-manifest-file.epub` | Drop | Fail: listed file missing. Warning: not in spine. |
| TC08 | `B07-spine-bad-idref.epub` | Drop | Fail: spine id `no-such-id` not in the manifest. |
| TC09 | `B08-no-nav.epub` | Drop | Fail: EPUB 3 requires a nav document. |
| TC10 | `B09-unclosed-tag.epub` | Drop | Fail: well-formedness, unclosed `<p>`. |
| TC11 | `B10-nbsp-entity.epub` | Drop | Fail: undefined entity `&nbsp;`. |
| TC12 | `B11-broken-links.epub` | Drop | Fail: missing file and missing anchor. |
| TC13 | `B12-missing-cover.epub` | Drop | 2 fails: missing archive file and missing cover. |
| TC14 | `B14-svg-script.epub` | Drop | Today: “No problems found” (F1). Desired: warn or fail on script / missing `scripted`. |
| TC15 | `B15-unicode-spaces.epub` | Drop | Today: “No problems found” (F1). Desired: warn/fail on spaces in the package URL. |
| TC16 | `B16-rtl-arabic.epub` | Drop | 0 fails (EPUBCheck also clean). Title `الميناء الهادئ` on the page and in the official txt. page-progression-direction is not checked (live-verified absence). |
| TC17 | `B17-fixed-layout.epub` | Drop | Today: “No problems found” (F1; Limitations disclose no fixed-layout rules). EPUBCheck fails missing viewport. |
| TC18 | `B18-encryption-xml.epub` | Drop | Today: “No problems found” (F1). Desired: fail or warn on `META-INF/encryption.xml`. |
| TC19 | `B19-not-an-epub.epub` | Drop | Fail: not a ZIP / not an EPUB. |
| TC20 | `B20-valid.kepub` / `B21-fake.mobi` | Drop | Today: rejected, toast “EPUB files files.” (F3). |
| TC21 | `B22-script-title.epub` | Drop | Today: “No problems found”, title shown as `=1+2`, script does not run (F1 + escaping). |
| TC22 | `B23-empty.epub` | Drop | “That file is empty.” No use spent. |
| TC23 | `B24-mimetype-wrong-content.epub` | Drop | Fail: mimetype content is not exactly `application/epub+zip`. |
| TC24 | V01 + Download report | Click Download report | 1 use. File `{name}-epub-check.txt`. |
| TC25 | Same report, 8 rapid clicks | Click Download report repeatedly | Only the first unique download charges (same-file skip). |
| TC26 | Copy report at N>0 | Click Copy report | Today: clipboard filled, 0 uses (F2). Policy question: should this be 1 use? |
| TC27 | Download or Copy at remain 0 | Click the button | Cap dialog with $1 and $4.99; no file and no clipboard change. Reading the on-page report still works. |
| TC28 | Viewport 320 / 360 / 390 | Open + drop V01 | Overflow 9 / 17 / 0 px in this Chromium run. |
| TC29 | `/ar/tool/epub-checker` | GET | 404. |
| TC30 | Locale tool URLs | GET es, fr, de, … | 200, English H1/title, `html lang` set, day and monthly prices present. |

Scripts in this package: `scripts/px199-probe.js`, `px199-live.js`, `px199-follow.js`, `px199-cap.js`. They are for the guest capture already done; rerun against a fresh guest and the same corpus.
