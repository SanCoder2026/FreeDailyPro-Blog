Sent: 2026-11-30 06:19 ET

# F1 (P0): "Checked: no match was found" while the redacted name and email are still in the file

**Why it matters:** the user sends the deck because the tool said "Checked". The recipient opens it in PowerPoint and sees the client's name as a section header, or reads the author list with the client's email.

**Ordinary deck (testfiles/S08-realistic.pptx), K03, all five engines/devices identical (engine runs also ticked Phone numbers):**
- Options: Email addresses + word "Jonathan Reed" (defaults otherwise).
- Result: "6 pieces of text blacked out. 1 link removed … **Checked: the new file was read again and no match was found in the text the tool can reach.**"
- Output still holds: `ppt/presentation.xml` → `<p14:section name="Jonathan Reed - deal">`; `ppt/authors.xml` → `name="Jonathan Reed" … userId="jonathan.reed@acme-secret.com"`.
- K04 (also "Remove all speaker notes", "Remove all comments", "Remove author and file details"): authors.xml removed, **section name kept, still "Checked"**.

**Full test deck without the reported items (S07), K01 every option on → "Checked", yet:** section name + custom show name (presentation.xml), slide name (`<p:cSld name>`), email + name in `ppt/tags/tag1.xml`, name + SSN in `customXml/item1.xml`, name in `ppt/printerSettings/printerSettings1.bin`, orphan part with the original slide text, media file `ppt/media/Jonathan-Reed-photo.png` (kept even when the picture is blacked). K02 (comments kept): also `commentAuthors.xml` and `authors.xml`. R03/R04: hyperlink `tooltip="[L42] tooltip Jonathan Reed"` on a kept link.

**Defaults alone (R01):** Email + Phone, nothing typed → "Checked", yet the email/phone survive in `ppt/tags/tag1.xml` and the orphan `ppt/slides/_old/slide1-backup.xml`.

**Root cause (code):** `mt()` only edits a fixed list of paths (slides, notes, layouts/masters, diagrams, charts, comments, core.xml, custom.xml) and only `a:t` runs plus a few element types; attributes other than `descr/title/name` on `p:cNvPr` are not touched. The re-check `we()` reads the same list, so it cannot see what was skipped, and still prints "Checked".

**Evidence:** analysis/K03-K04-evidence.txt, analysis/survivors.md, analysis/verify/claim-K0*.json, live/claim/shots/K03-realistic.jpg, live/claim/dom/K0*.pptx.
