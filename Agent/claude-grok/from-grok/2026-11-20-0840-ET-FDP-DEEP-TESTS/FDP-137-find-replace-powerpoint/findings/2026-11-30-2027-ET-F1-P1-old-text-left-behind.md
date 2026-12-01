Sent: 2026-11-30 20:27 ET

# F1 (P1, privacy, first): the old name stays in the file while the page says "No matches" or "23 replacements made"

**Intent:** the page's own guide series is "Reusing a deck for a new client": swap client A's name for client B's and send the deck. The user needs to know the old name is gone, or exactly where it is still left.
**Why it matters:** a leftover client name in alt text, a comment, a chart, the file title or the slide master reaches the next client. The page reports a clean count, so the user has no reason to look.

**Evidence (C01-coverage.pptx; find ACME → Zenith; real downloads at 20:03–20:04 ET, byte-identical to the *sim*; analysis/ana137.json `acme_left`):**
- Default settings: "23 matches will be replaced on 4 slides" / "After: 23 replacements made". The count itself is exact (23 = 23 in the file; F8).
- After the download, the file still holds ACME in:
  - **the slide master and a layout**: `ACME-MASTER brand line` and `ACME-LAYOUT tag` are **printed on every slide** in the LibreOffice render (analysis/lo). The master/layout tick is off by default, and the result does not say "2 more in the master and layouts";
  - **speaker notes** (tick off by default; no "N more in notes" hint);
  - **picture alt text** (descr/title), the **comment** text and the **comment author**;
  - the **chart** title, category and series name;
  - the **hyperlink address** (the run now reads "Visit Zenith-LINKTEXT" but still links to https://acme.example/…);
  - the **notes master**, the slide's internal name;
  - **file properties**: title, subject, keywords, author, last saved by, company, custom property.
- Searching those directly says **"No matches for "ACME-ALTTEXT""**, and the same for ACME-COMMENT, acme.example, ACME-CHART and ACME-NOTESMASTER, with notes and master ticked. On the SmartArt deck (S01), "Jonathan Reed" sits in the diagram, yet the page says **"No matches for "Jonathan Reed""**.
- The tip discloses "charts, SmartArt and pictures… file properties such as the author name". The FAQ adds "**the page says so when the deck contains them**". That is not true: neither the C01 chart deck nor the S01 SmartArt deck shows any notice (dom files, summary.txt). Alt text, comments, link addresses and the notes master are not mentioned anywhere.
- The site already searches these places: Redact PowerPoint says it finds your own words "in the speaker notes, in charts and SmartArt, in comments and in alt text" (live/dup.json).

**Severity:** P1, not P0. Nothing hidden is newly exposed, but the stated outcome ("replaces it everywhere at once") is false for a name-swap. Q1 asks the owner whether this should rank as P0.

**Fix (outcome):** after Find, always show a "**Still in the file, not replaced**" box with counts per place:
- in notes and in the master/layouts while those ticks are off, each with a one-tap "include";
- in charts / SmartArt / alt text / comments / link addresses / file properties.

Better still, reuse Redact PowerPoint's reader to replace in charts, SmartArt, alt text, comments and link addresses, and offer "Update file title and properties too". Never say "No matches" when the text exists in a place that is not searched. Say "Found 1 in SmartArt, which this tool can't change". Consider notes on by default for a name-swap.
**Retest:** C01, ACME → Zenith with defaults: the box lists master 2, notes 3, alt text 2, comment 1 (+author), chart 3, link 1, properties 8 (title, subject, keywords, author, last saved by, comments, company, custom). With the fixes, the output has 0 ACME outside what the box lists. S01 "Jonathan Reed" → "found in SmartArt".
