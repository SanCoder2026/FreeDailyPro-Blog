Sent: 2026-12-01 17:34 ET

# F6 — Cross-tool findings (reproduction)

| Finding | Result on #180 |
|---|---|
| #173 table-count typo (`4.200`, `7.5`, `1e9`, `0`, `201`) | **Reproduced** live (4→27 free, 7→51, 1e9/201 clamp 200→1,595 free, 0 tables allowed). |
| #173 comma typo `1,5` / `49,99` | **Not retyped** here; same JS, recorded in #173. |
| #175 / #177 plus-ones inflation | **N/A / not opened.** Sample plus-ones are empty; the compact + control was not typo-tested. |
| Unit handling (ft vs m) and scale | **Pass** on Fill rows at 30×20 m, 3×3 booths: 180 of 600 m² (30%) matches the engine. Hall `4.200` is 4.2 m. `0` width also showed a bogus "of 1 (18000%)" area. Official drawn-vs-entered PDF UNVERIFIED-GATED. |
| CSV BOM, Nom, semicolons, formula escape | Official CSV UNVERIFIED-GATED. Guest/seating exporters are the same shared module as #168 / #173 (BOM + `'` escape). |
| Non-Latin names in chart / cards / files | Official PDFs UNVERIFIED-GATED (same engines as #173 / #153). Fatima Al-Sayed is stored in the project and appears in the uncharged label list after "Use guest names." |
| Big layouts (hundreds of guests, 50 tables) | **Not retested** live. Tables clamp at 200; seats per table at 50. Same engines as the siblings. |
| Word `nodebuffer` (#158) | **N/A** — no Word button. |
| Form lost on reload / crash | **Not reproduced** for guests and seating (Sample offsite, 8 guests, 5 seated survive reload). Floor drawing is not in the shared project object. |
| Cap dialog and trial mark | **Reproduced**: "Today's trial uses are used up…"; $9.99 / $3. Official mark on a real PDF UNVERIFIED-GATED. |
| Ctrl+P / preview / image bypass | **Reproduced**: 3-page Letter print at 0, no mark, includes chrome. Official PNG UNVERIFIED-GATED. |
| My event bar and guest-pass key warning | **Reproduced.** Sample carries to #173 (Maya, seated, Professional 10), #179 (Maya), #177 / #168 / #192 (project name). #194 Booth Layout did not show the Sample offsite name on first paint (floor is not in the project). Save locked at 0. Guest-pass key warning is on the bar. |
| Sample button | **Pass**, uncharged. Leaves 2 assignable guests unseated and the floor empty. |
| Mobile overflow, /ar 404, English locales | **Reproduced** (329 vs 320, 377 vs 360; /ar 404; English H1). |
| Per-file charging, double count, preview charged | **UNVERIFIED-GATED.** Sample, Fill rows and Use guest names uncharged. All exports, Copy, Blank CSV and Save locked at 0. |
| Header/footer collisions | Official PDFs UNVERIFIED-GATED; same engines as #173 / #153 / #194. |
| Wrong blog/FAQ / 404 slugs | **Reproduced**: no official blog for this slug; #173 guide does not name this pack; FAQ "same project" does not match the unstored floor drawing. |
