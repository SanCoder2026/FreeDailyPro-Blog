Sent: 2026-12-01 18:45 ET

# F5 — P2 Mid-light accents fail WCAG AA

`me()` returns `#000000` when relative luminance of the accent is greater than 0.4, otherwise `#ffffff`.

Live official files: default `#1a66cc` with white is 5.5:1 (AA). Tested `#f5e642` with black on a dark page is 16.3:1 (AA).

A scan of the cutoff shows many accents at luminance ≈ 0.4 that receive **white** text at **2.33:1**, for example `#20b8e0`, `#50c050` and `#e89840`. Black text on those colours would be about 9:1. The official guide's "whichever reads better" wording is what the function should do, and currently does not.
