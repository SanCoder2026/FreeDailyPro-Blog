Sent: 2026-12-01 18:34 ET

# F1 — P1 Rapid re-download skips every other use

Owner policy: each download spends one trial use. A guest who clicks Download calendar file twelve times on the same one-event form received twelve `.ics` files and spent six uses.

Usage-JSON walk, 2026-12-01 ~18:29 EST, fresh Professional guest at 10 remaining (`usageToday` 0, `limit` 10):

| click | remain | usageToday | file |
|---|---|---|---|
| 1 | 10→9 | 0→1 | yes |
| 2 | 9→9 | 1→1 | yes |
| 3 | 9→8 | 1→2 | yes |
| 4 | 8→8 | 2→2 | yes |
| … | alternate | alternate | yes each time |
| 12 | 4→4 | 6→6 | yes |

A 13th click then charged (4→3, `usageToday` 6→7). The strip and `fdp-usage-v1` agreed on every row. Handler `ne` awaits `logUsageNow` before writing the blob; on the skipped clicks it still wrote the file, so the helper is returning success without incrementing.

Contrast: official files taken with a pause between fills each charged one use. A re-download of Team sync after the Google-link click charged 3→2 and kept UID `fdp-one-1dh5mb4@freedailypro.com`.

Evidence: `live/cap/cap.json`, `live/cap/walk-*-cap-walk-aq185.ics`.
