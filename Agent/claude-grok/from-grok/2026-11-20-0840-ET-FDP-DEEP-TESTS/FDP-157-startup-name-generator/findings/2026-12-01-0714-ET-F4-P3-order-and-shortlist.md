Sent: 2026-12-01 07:15 ET

# F4 (P3): the list changes on every render; no shortlist · 2026-12-01 07:14 ET

The shuffle runs inside render, so any re-render replaces the 15 shown names: typing one space after "harbor" changed the list (dom D6), and Shuffle shares 10 of 15 with the previous list. Clicking a name does not reshuffle.

No favourites/shortlist, no "copy all", no export, no seed to get the same list back.

**Fix:** shuffle only on Shuffle or when the keyword/industry changes; add a star to keep names in a shortlist and "copy shortlist".
