Sent: 2026-12-01 16:57 ET

# F6 — Cross-tool reproduction (#163–#176)

| Finding | This URL |
|---|---|
| European / odd number misreads | **Reproduced (#168):** plus-ones `1e9`→19, `4.200`→420, `10-20`→102, `1e3`→13; People coming inflated. Labels Copies `4.200`→4200 (same #153 stripping). Zero plus-ones stays a normal 5, no Infinity/NaN. |
| Date / UTC “today” after 7 pm ET | **N/A** on official badges (no date line). Arrival/departure in the CSV are calendar dates (`2026-11-12`). |
| CSV / import quirks | **Reproduced:** French `Nom` rejected. Formula names import as text. Official export helper prefixes `= + - @` with `'`. BOM present. |
| Non-Latin names | **Not reproduced as a drop:** CJK, Arabic, accented and emoji names imported as text. Official badges extract Fatima Al-Sayed as text. Official CJK badge PDF UNVERIFIED. |
| Long lists | **Not a problem here:** 300 rows imported in ~1.8 s. |
| Word `nodebuffer` | **N/A** (no Word button). |
| Form lost on reload / crash | **Not reproduced** for guests: Sample offsite and all eight names survived reload. No crash on typo or long import. |
| Cap dialog and mark | **Reproduced (Premium):** “Today's trial uses are done”, 2 uses, $9.99 / $3, mark-removal sentence. Official badges PDF has the pill; Ctrl+P does not. |
| Ctrl+P / preview bypass | **Reproduced:** 3-page guest-list print has no mark and includes chrome. Badge preview is uncharged. |
| My event bar, pass-key, carry, Save | **Reproduced.** Bar and pass-key warning present. Sample offsite carried to #168, dietary, name-badge-maker, #173, #171, #175, #176, #165, #167 (Professional siblings still showed 10 remaining). Save locked at 0. |
| Sample buttons | **Reproduced**, uncharged. |
| Mobile overflow, `/ar`, English locales | **Reproduced:** 320→329, 360→377; `/ar` 404; other locales 200, English H1. |
| Per-file charging | **Partly verified:** one use per official badges PDF and per CSV; no double count; sample and door check uncharged; Copy 0 when unknown. Excel / labels / Test page with uses UNVERIFIED. |
| Header/footer collisions | **Not seen** on the 5-badge official page (sixth slot empty). Risk if that slot is filled is unchecked. |
| Blog / FAQ charging sentences and 404 slugs | **Partly:** official badge guide correctly says each export is one use; several name-like slugs 404. FAQ omits Save / Test page / blank CSV. |
