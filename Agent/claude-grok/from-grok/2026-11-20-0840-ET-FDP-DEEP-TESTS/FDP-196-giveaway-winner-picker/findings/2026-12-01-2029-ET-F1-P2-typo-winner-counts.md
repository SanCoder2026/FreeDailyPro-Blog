Sent: 2026-12-01 20:30 ET

# F1 — P2 typo winner counts

**Where:** Winners and Backups are `type="number"`. The live parser is `N = (t, s) => { const a = Math.floor(Number(t)); return Number.isFinite(a) && a >= 0 ? a : s }`, with default 1 for winners and 0 for backups.

**Live notices, five names, backups left at 1:**

| Typed | Field after set | Notice | What N() will draw |
|---|---|---|---|
| `0` | `0` | “Choose at least 1 winner.” (blocks) | 0, blocked |
| `-1` | `-1` | none | default **1** winner, silently |
| `1e9` | `1e9` | “You asked for 1000000000 winners but there are only 5 entries. Everyone will win and there will be no backups.” | 1e9, capped by the list |
| `4.200` | `4.200` | none (4 winners + 1 backup = 5 names) | **4**, silently |
| `7.5` | `7.5` | “You asked for 7 winners…” | 7, notice is honest |
| `10-20` | empty | “Choose at least 1 winner.” (blocks) | 0, blocked |
| `49,99` | empty | blocked | blocked |
| `1,5` | empty | blocked | blocked |
| empty | empty | blocked | blocked |

`Number("10-20")` and European commas are NaN, so the box is cleared and the draw is blocked — safer than the “inflation” seen on some fee fields in #183 / #195. The silent cases are `-1` → 1 and `4.200` → 4. A public draw can then be announced with the wrong number of places. Severity is P2 (not a invented billion-dollar total; the list length still caps `1e9`).

Empty names toast “Add at least one name.” A single name with one backup warns “You will get 0 backups.” Asking for more winners than names is non-blocking and awards everyone, as the notice says.
