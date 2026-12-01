Sent: 2026-12-01 17:25 ET

# F6 — Cross-tool findings (reproduction)

| Finding | Result on #179 |
|---|---|
| European / odd number typo in money and count boxes | **Reproduced** on Move times and Move dates (`4.200`→4200, `7.5`→75, `1e9`→19, `1,5`→15). Catering People: `4.2` rounds up to 5; `1e9` clamped at 100,000; `0` → 0 quantities, no Infinity/NaN. Gap box does not strip typo characters. |
| #166 Move-times typo (clocks to 23:59) | **Reproduced** (same JS; live 4200 minutes, 7 clocks held at 23:59). |
| #164 Move-dates typo | **Reproduced** as shown values (same digit-strip). Not applied. |
| Bare `5:30` → 05:30 (#166 / #172 P1) | **Reproduced** on CSV import and accepted on cue "Type it here." `5:30pm` correctly 17:30. |
| `17h30`, `5.30pm`, impossible 25:99 | **Reproduced** as rejected (import) or skipped (typed cue). |
| Overnight / end before start | **Reproduced**: `23:00-01:00` flagged "ends before it starts." |
| Sum of durations vs total shown | **N/A / pass** on the sample: cue "1 h 30 min" was for the typed two accepted AM/PM blocks, not the sample. Sample dinner has no end so no length is shown. |
| UTC "today" after 7 pm ET | **N/A** this run (test was ~17:07–17:22 ET, before 19:00). Empty schedule day defaulted to Tuesday, 1 December 2026 (local today). |
| CSV BOM, quoting, semicolons, Nom headers | Import: French headers (Nom, Jour, Début) rejected, missing Title/Day/Start. Semicolon file not accepted as a comma CSV. Official CSV BOM/escape UNVERIFIED-GATED; exporter code has UTF-8 BOM and formula escaping (same as #166). |
| Formula injection `= + - @` | Import stored `=CMD\|calc`, `+123`, `@SUM(A1)` in the project. Official export escape UNVERIFIED-GATED; shared exporter prepends `'`. |
| Non-Latin names in output / file names | Accented `Présentateur` stored in the project. Official PDF/file-name behaviour UNVERIFIED-GATED; same programmePdf / cue engines as #162 / #172. |
| Long lists (hundreds of rows) | **Not retested** live (pool and time). Same engines as the Professional siblings. |
| Word `nodebuffer` (#158) | **N/A** — no Word button on any step. |
| Form lost on reload / crash on odd saved data | **Not reproduced** for the sample: Sample offsite and the Friday preview survived reload. Catering state is not in the project object (risk if the user expects it to persist across steps/reloads). |
| Cap dialog and trial mark | **Reproduced**: "You've used today's trial uses" / "Today's trial uses are used up…"; $9.99 and $3; mark language for PDFs and Images. Official trial-mark on a real PDF UNVERIFIED-GATED (same engines as #162 / #172). |
| Ctrl+P / preview bypass | **Reproduced**: 3-page Letter print at 0 remaining, no mark, includes chrome. |
| My event project bar and guest-pass key warning | **Reproduced**. Sample carries to #166 (sessions, Maya, Welcome), #164 (Maya as task owner; Event date still Wedding 2027), #176 and #178 (project name). #162 / #172 show the Sample offsite project; session titles may sit in the programme/cue source rather than the first paint. #191 shows the project name; catering heads are not auto-applied. #285 Online Timer does not show the event name (Stage mode is local). Save project is locked at 0. Guest-pass key warning is on the bar. Professional siblings stayed at 10 uses; other Premium apps at 0. |
| Sample button | **Pass** — uncharged, fills six sessions, three tasks, eight guests. |
| Mobile overflow, /ar 404, English-only locales | **Reproduced** (329 vs 320, 377 vs 360; /ar 404; English H1 on locale pages). |
| Per-file / per-click charging, double count, preview charged | **UNVERIFIED-GATED**. Sample and import uncharged. All export, Copy, Blank CSV and Save locked at 0. |
| Header/footer collisions | Official PDFs UNVERIFIED-GATED; same cue-sheet mark-vs-page-number issue as #172 at the engine level. |
| Wrong blog/FAQ / 404 slugs | **Reproduced**: Event Day Schedule still called a Premium app with 2 uses in `/blog/build-run-of-show-cue-sheet-and-timer`. Name-like blog slugs 404. FAQ omits that Copy, Blank CSV and Save are metered. |
