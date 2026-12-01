Sent: 2026-12-01 07:15 ET

# F5 (P3): long input changed silently; long names cut on phones · 2026-12-01 07:14 ET

- Input stops at 40 characters; each word is cut at 20 letters; only the first 3 words are used ("alpha beta gamma delta" → AlphaBetaGamma…). No message.
- At 360 px, "supercalifragilistic expialidocious" gives 15 names that are all cut with "…" (`live/dom/truncate-360.png`); there is no title/tooltip, so the full name is only visible after copying.

**Fix:** a note when words are dropped or cut; wrap names in the grid (or a title attribute).
