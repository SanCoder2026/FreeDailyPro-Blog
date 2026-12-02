Sent: 2026-12-01 20:30 ET

# F6 — Cross-tool reproduction

| Issue | This tool | Recent siblings |
|---|---|---|
| Professional pool flicker (contexts at 0 or at 10 after 19:00 ET) | Reproduced (probe 0; official hunt 4 opened at 10; cap guest displayed 10 then first Save synced to `usageToday` 10) | #194, #195 |
| Rapid same-file CSV skip | N-A as a skip: Download record is unmetered while uses remain (13 clicks, 0 charges), then blocked at 0 | #194, #195: 12 clicks, 1 charge on a metered CSV |
| Copy unmetered while uses remain | Reproduced (0 uses at 9 remaining) | #188–#195 |
| Copy blocked at 0 | **Not reproduced** — Copy at 0 still wrote the clipboard | #195 blocked Copy at 0 |
| Draw / generate at 0 | **Draw again at 0 produced a new numbered result** | Most siblings cap the generate action |
| Cap “PDF/image mark” sentence | Reproduced on Download and Save (no official PDF/PNG) | #194, #195 |
| Ctrl+P at 0 unmarked + chrome | Reproduced, 2 Letter pages, includes the new draw | #185–#195 |
| Hero “Ads-free unlimited usage,” no tier chip | Reproduced | #190–#192, #194, #195; #193 had both right |
| Official PDF Helvetica / UTC date | No official PDF. CSV `Date` uses `toISOString().slice(0,10)` → 2026-12-02 after 19:00 ET | PDF date on other tools; same UTC-day pattern |
| `/ar` 404, English H1, overflow 9 / 17 | Reproduced | Sitewide recent tools |
| Typo inflation (`10-20` → 1,020, `1e9` → 19) | **Not reproduced** on winner counts; those strings clear the box and block. Silent cases are `-1`→1 and `4.200`→4 | #183, #184 merch, #195 fees |
| Same draw engine as #184 | Live `GiveawayWinnerPicker-DGwVhqad.js` sha256 starts `0f3e92f34a01a20c…`, the hash #184 recorded. `random-DRWu2o-X.js` is the same module name. |
