Sent: 2026-12-01 18:20 ET

# F6 — Cross-tool findings

| Finding | Result | Notes |
|---------|--------|-------|
| European / odd numbers | Reproduced (merch people); winner boxes cited from parser | People `1e9` → $11.425B (same as #169). `4.200`→4, `7.5`→7, `0`→$0. `49,99` cited from #169 same hash. Winner `N()` is `Math.floor(Number)`. |
| Date / time / UTC today after 7 pm ET | Code path, not live-hit | Record stores local + `toISOString()`; CSV Date column is `toISOString().slice(0,10)` (UTC date). This run was 18:15 EST (still 23:15 UTC on 1 Dec). R1 after 19:00 EST. No entry-deadline field. |
| CSV / import / formula injection | Partial | No entries CSV import (paste or guest list only). Writer `T()` escapes `= + - @` and writes a BOM; official file not captured (R1). Unquoted formula name can be pasted as an entry. |
| Fairness / randomness | Code reviewed; live draw gated | `crypto.getRandomValues`, rejection sampling, no replacement, weights, SHA-256, discarded re-draws disclosed. Not a silent "draw until you like it." |
| Non-Latin names | Partial | Accepted in the box; official print UNVERIFIED-GATED. |
| Big lists | Not fully tested | R10. |
| Word `nodebuffer` | N/A | no Word export |
| Form lost on reload | Reproduced | Draw names and merch edits lost; project name and guests remain. No crash. |
| Cap dialog and trial mark | Partial | Cap at 0 with $9.99 / $3. Official mark UNVERIFIED-GATED. |
| Ctrl+P / screenshot bypass | Reproduced | 2 Letter pages, 18:15:17 EST, no mark. |
| Project bar / pass key / Save at 0 | Reproduced | Warning present. Save capped. Draw is a write button and is metered. Merch/draw not written back to the project. |
| Sample buttons | Reproduced | Uncharged; fills the Event project (8 guests); merch uses hardcoded defaults + 5 confirmed heads. |
| Mobile overflow, `/ar`, English locales | Reproduced | 9 / 17 px; `/ar` 404; prefixes 200 English. |
| Per-file / re-draw / preview charging | UNVERIFIED-GATED | Draw is coded to spend a use; official counts not captured. |
| Header / footer collisions | N/A this run | no official PDF |
| Wrong blog / FAQ / 404 slugs / official guide | Reproduced | Official guide exists; #169 labelled Premium (wrong); FAQ omits Draw charging; slug 404s are not official. |
