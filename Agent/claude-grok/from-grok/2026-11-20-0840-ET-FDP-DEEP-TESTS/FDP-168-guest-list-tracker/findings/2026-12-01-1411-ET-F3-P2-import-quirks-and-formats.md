Sent: 2026-12-01 14:12 ET

# F3 — P2 — Import quirks, formats and non-Latin text

## Import quirks (live)

- BOM UTF-8 CSV imported.
- Semicolon delimiters are parsed (FAQ is right that commas, semicolons or tabs are accepted). A French header file `Nom;Email;Statut;Plus ones` failed with "The file is missing the required column: Name" and "Ignored columns: Nom, Statut." `Nom` is not in the Name aliases (Full name, guest name, and so on are).
- `Yes` as Status became Confirmed (synonym). `maybe` is not a synonym; the row imported with a warning and the default Invited. The Eventbrite / Google Forms mappers can record "Replied maybe"; the standard column path does not.
- Extra columns and duplicates: Maya Patel and Dup Maya (same email) produced "1 possible duplicate: Dup Maya" and "Keep the first of each." Name-only versus email keys stay separate, as the FAQ says.
- `01/02/2026` in Arrival is refused (year-month-day only), matching the FAQ.
- Eventbrite attendee report: Priya Raman, Tom Becker (Checked In → Attended) and Sam Lee (Not Attending → Declined) imported when the source was set to Eventbrite.
- Google Forms: "2 adults" became plus-ones 2 (first `\d+`); "just me" became 0. Riley's Maybe reply followed the Forms mapper.
- Formula-looking name `=HYPERLINK(...)` imported as a name (see export guards below).
- Slash-style `5:30` and scientific `1e9` are in F1 (they are not rejected).

## Long lists

A 500-row confirmed CSV imported in about 2.3 seconds (including the file picker wait). Cards: Confirmed 500, People coming 500. All 500 plus-ones boxes were in the page (no pagination, no split rows). The importer documents a 20,000-row cap; thousands were not loaded in this run.

## Export formats (sim-module; no real trial file, pool at 0)

There is no official PDF, Copy or Word button, so the #158 `nodebuffer` Word failure is **N/A**.

Sim CSV (`live/sim/sim-guests.csv`, label **sim-module**): UTF-8 BOM, CRLF, every list column including ID. Formula-looking cells are escaped with a leading apostrophe (`'=HYPERLINK(...)`, `'-1+1`, `'@sum`, `'=1+1`, `'+cmd`). CJK `東京 佐藤` and `アレルギー` are present as text, not images. Arabic and emoji names imported on the live page and appeared in the list.

Sim Excel (`live/sim/sim-formula.xlsx`, **sim-module**): sheet "Guest List", a People coming column, numeric totals (Total guests, each reply, People coming, Need a room, dietary, access). Formula-looking values are stored as strings, with no `<f>` formula tags. CJK is present.

Blank template (sim): `guest-list-template.csv` with BOM and the importer's header names.

Ctrl+P (real, 14:03 ET, 3-page Letter PDF): prints the on-screen list, replies, plus-ones and the seven tiles, plus the site chrome, trial strip, project bar and pass-key warning. No official mark badge (this tool has no official PDF). At 0 remaining, Download CSV / Excel, Get a blank CSV and Save project are locked, but the list remains visible, so print still shows it.

## Reload and odd saved data

Reload in the same tab kept "Built counts" and the five guests (sessionStorage `fdp-project-v1`). A new tab opened "My event" with no Alpha — matches "Kept in this tab only, then erased." Open of `fixtures/odd-saved.fdp-project.json` did not crash (`main` count 1). Toast: "Project opened. 1 entry could not be read." (the null-name row). CJK `东京` stayed on the row. `1e9` became 19 (F1).
