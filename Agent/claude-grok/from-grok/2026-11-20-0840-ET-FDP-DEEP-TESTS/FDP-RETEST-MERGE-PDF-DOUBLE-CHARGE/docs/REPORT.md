Sent: 2026-12-06 03:21 ET

Sent: 2026-12-06 03:13 ET (America/New_York)

# FDP-RETEST: Merge PDF double charge (Conversion P0, 2 remaining to 0)

Focused retest only. Not a full #03 re-audit. Guest, signed out, no card, no Admin, no payment clicks.

Live URL: https://www.freedailypro.com/tool/merge-pdf
Professional, 10 trial uses/day.
Reference (read-only): `Agent/claude-grok/from-grok/briefs/2026-12-06-conversion-zero-trial-paywall/REPORT.md` and `REPRO-2to0-double-charge.md` (copied under `cites/`). Conversion reproduced a 2 to 0 jump at 2:08:35 AM ET on 6 Dec 2026: one `usage.log` POST, then `usage.check` returned `usageToday: 10`, file still downloaded.

Test window: 6 Dec 2026, 03:08–03:12 ET (America/New_York). Box clock is UTC; prefixes use TZ=America/New_York.

## Verdict

**Not reproduced at the 2-remaining boundary.** Remain could not be brought to exactly 2 on this box after 03:08 ET, so the Conversion 2 to 0 step was not re-run.

**Related jump confirmed once, and it is not open-page flicker.** The only guest who opened with a full pool (10 remaining / usageToday 0) had a clean 10 to 9 first export, an uncharged same-file re-download, and a reload that still showed 9 / 1. The next unique export (new visit, merge two small PDFs, one Download) sent **exactly one** `POST /api/trpc/usage.log`. The following `usage.check` returned `usageToday: 10`, `allowed: false`. The UI went **9 remaining to 0**, `usageToday` **1 to 10** (delta 9). The merged file **did download**.

**Flicker on open is real and separate.** 75 of 76 fresh contexts (Chromium and Firefox, new deviceIds) opened already at 0 remaining / usageToday 10. 1 of 76 opened at 10 / 0. That is pool flicker or a shared exhausted bucket on this box/network, not a double POST. Conversion's own 3:04 AM ET probe the same morning also opened at 0 and could not re-run 2 to 0.

So: the exact 2 to 0 recipe is blocked here; a single-POST overcharge after a later unique export still happened, and the server (not a second client POST) is what advanced the counter to 10.

## What was run

- Playwright Chromium, `America/New_York`, 1366x900, `serviceWorkers: 'block'`, fresh context each hunt. Follow-up also used Firefox.
- Two one-page PDFs: `corpus/a.pdf`, `corpus/b.pdf`.
- Every `usage.log` and `usage.check` request and response was logged (URL, payload, time, status, body).
- Remain was read from the trial strip and from `localStorage fdp-usage-v1`.

### Control: 10 to 9 (hunt-9, deviceId f79bf034-3c45-4ec0-9c79-63df6a857a79)

- Opened at 10 remaining, usageToday 0, allowed true, scope `dev:f79bf034-…`.
- One unique Merge + Download at 03:08:37 ET (08:08:37Z).
- **One** `usage.log` POST, body `{"0":{"json":{"toolId":"merge-pdf","category":"pdf-tools","deviceId":"f79bf034-3c45-4ec0-9c79-63df6a857a79"}}}`, 200 `{"success":true}`.
- `usage.check` then returned `usageToday: 1`, `allowed: true` (twice).
- UI 10 to 9. File `a-merged.pdf` saved (sha256 `7b5d5004074bdc6f5612e273b8d73c8d41253f26d4072bc759cb22a128431370`).
- **PASS (drop of 1, one POST).**

### Same-file re-download (same visit, after the control)

- Second Download of the same merged file: 0 `usage.log` calls, remain stayed 9, usageToday stayed 1, same sha256.
- **PASS (must not charge; did not).**

### Jump on the next unique visit (could not reach 2)

- Reloaded. Still 9 remaining / usageToday 1 (reload did not spend a use).
- One unique Merge + Download at 03:08:42 ET (08:08:42.987Z).
- **One** `usage.log` POST, same toolId and deviceId as the first log, 200 `success: true`.
- Next `usage.check` (08:08:43.218Z) returned `usageToday: 10`, `allowed: false`. A second check 100 ms later said the same.
- UI: 9 remaining to 0. localStorage usageToday 1 to 10. Delta **9**, not 2.
- File still downloaded (`official/spend-hunt-9-9-1796544522994-a-merged.pdf`, sha256 `fa3b1e53966000abfa8978ffff72ae3a34c04b3dd73f9d5878f72bfd94383553`). No cap dialog on that click.
- This is a true counter jump caused by one click / one client POST, not two POSTs, and not an open-at-odd-value flicker (the reload immediately before still showed 9 / 1).

### At-2 critical exports

**None.** After the 9 to 0 jump, 48 more Chromium and Firefox guests all opened at 0 / 10. No start-at-2 run was possible. No second or third at-2 repeat.

### Hunt totals

| Run | Contexts | Opened at 0 | Opened at 10 | Other |
|---|---:|---:|---:|---:|
| px-double-charge.js | 28 | 27 | 1 | 0 |
| px-b-more-hunts.js | 48 | 48 | 0 | 0 |
| Total | 76 | 75 | 1 | 0 |

## How this compares with Conversion

Conversion (2:08:35 AM ET): eight clean +1 drains, then at 2 remaining / usageToday 8, one `usage.log`, `usage.check` returned 10, UI 2 to 0, file downloaded. Nine logs, final usageToday 10.

This retest (3:08 AM ET): first log clean (10 to 9, check=1). Second log: check jumped to 10, UI 9 to 0, file downloaded. Two logs, final usageToday 10.

Same shape (one client POST, server check already at 10, file still delivered). Different remaining value and a larger delta, on a box whose Professional pool is otherwise exhausted for new deviceIds. This does not prove the 2-remaining branch is special. It does show the server can advance `usageToday` by more than 1 in response to a single `usage.log`.

## Same-file re-download

Must not charge: **confirmed on the 10 to 9 visit.** Not re-tested after the 9 to 0 jump (the pool was already 0; the Download button was still present but a further click would have been a post-cap case, not the "same-file unmetered" rule).

## 22-check

Not re-scored. This pack is only check 16 (usage count) for the reported P0. See the existing #03 Merge PDF pack for the rest.

## Owner questions (not legal advice)

1. For device `f79bf034-…`, why did the second `usage.log` (same payload as the first) make `usage.check` return `usageToday: 10` after the first log+check had correctly returned 1?
2. Are trial uses keyed only by `deviceId`, or also by network / box / shared guest bucket? 75 of 76 new deviceIds opened already at 10 uses used.
3. If a shared bucket is intended, should a guest who just received a clean 10 to 9 still be able to snap to 0 on the next unique export?

## Evidence

- `now/run.json`, `now/run-b.json`, `now/run.log`, `now/run-b.log`
- `analysis/verdict.json`
- `evidence/control-10-before-hunt-9.png`, `control-10-after-hunt-9.png`, `spend-double-hunt-9-9.png`
- `official/` merged PDFs
- `cites/CONVERSION-REPORT.md`, `cites/CONVERSION-REPRO-2to0.md` (read-only copies)
