Sent: 2026-12-01 16:57 ET

# F1 — P1: Plus-ones typos inflate People coming

The Guest list step is Guest List Tracker. `GuestListTracker-CeWORCxi.js` and `guestImport-DkqUCJzZ.js` are **identical** to #168 (and the tracker copy used in #175).

The plus-ones box is not `type=number`. On each keystroke it does `.replace(/\D/g, "").slice(0, 3)` then `Math.min(Number(l), 1000)`. Live on this URL, 2026-12-01, America/New_York, no use spent (pool already 0):

| Typed | Shown | People coming (sample baseline 5) |
|---|---|---|
| (empty / `0`) | `0` or empty | **5** (no Infinity/NaN) |
| `1e9` | `19` | **24** (5 − 1 + 20, Maya becomes 1+19) |
| `4.200` | `420` | **425** |
| `10-20` | `102` | **107** |
| `1e3` | `13` | **18** |

The same stripping is why #168 saw `49,99`→499 and import of `5:30`→530. A headcount handed to a caterer, venue or hotel from this typo is P1. The official sample and official `guest-list.csv` were not downloaded with a typo in them; the live tiles are enough.

Suggested direction: reject values that are not a whole number of extra people, instead of stripping letters and punctuation. Do not use the word “free” in new copy.
