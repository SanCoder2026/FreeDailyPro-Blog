Sent: 2026-12-06 03:21 ET

Sent: 2026-12-06 03:13 ET (America/New_York)

# Reproduce

Guest Chrome, America/New_York, signed out. https://www.freedailypro.com/tool/merge-pdf
Two small PDFs: `corpus/a.pdf` and `corpus/b.pdf`.

## A. 10 to 9 control (passed at 03:08:37 ET)

1. Fresh profile. Confirm strip `10 remaining today` and `fdp-usage-v1.usageToday` 0.
2. Upload the two PDFs, Merge 2 PDFs, Download Merged PDF.
3. Expected and actual: one `POST /api/trpc/usage.log?batch=1`, check returns `usageToday: 1`, strip 9 remaining.
4. Download the same file again without reloading. Expected and actual: no `usage.log`, counter unchanged.

## B. Jump on the next unique visit (captured at 03:08:42 ET; not the 2-remaining case)

1. Reload. Confirm still 9 remaining / usageToday 1.
2. Watch the network for `usage.log` and `usage.check`.
3. Upload, Merge, Download once.
4. Actual: one `usage.log` (success true); `usage.check` returns `usageToday: 10`, `allowed: false`; strip 0 remaining; file still downloads.

## C. Conversion's 2 to 0 recipe (not re-run; remain=2 was not reached)

1. From 10, do unique exports on separate visits until the strip shows 2 remaining and usageToday is 8. Each of those steps should change the counter by exactly 1.
2. Reload. Confirm still 2 / 8 before any Merge.
3. One Merge+Download. Expected: one `usage.log`, usageToday 9, 1 remaining, file downloads.
4. Conversion's actual at 02:08:35 ET: one `usage.log`, check `usageToday: 10`, strip 0 remaining, file downloads.

On this box at 03:08–03:12 ET, step 1 failed because the second unique export already jumped 9 to 0, and 75 later fresh guests opened already at 0.
