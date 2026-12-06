Sent: 2026-12-06 03:21 ET

Sent: 2026-12-06 03:05 ET

# REPRO: Merge PDF double charge at 2 remaining (2→0)

For Claude and the Testing bot. Read-only. Do not click Monthly, Day Pass, Quick Buy, or Continue to payment. Do not type an email. Do not create a Stripe session.

A fresh signed-out profile probed at **3:04:51 AM EST, Sunday, December 6, 2026**, already opened at `0 remaining today` / `usageToday` 10 (new `deviceId`, same box/network). The 2→0 step could not be re-run this morning. Steps and numbers below are from the **2:06–2:16 AM EST** run the same night, which did reproduce it.

## 1. Environment

- Signed out. Fresh browser profile (no cookies, no existing `localStorage`).
- Headless Chrome (`/usr/bin/google-chrome`), viewport **1366×900**, locale `en-US`, timezone `America/New_York`.
- Two tiny PDFs (any one-page files). The original run used `evidence/shared/a.pdf` and `evidence/shared/b.pdf`.

## 2. Starting state

1. Open `https://www.freedailypro.com/tool/merge-pdf`.
2. Confirm a clean Professional pool:
   - UI strip: `Trial: 10 uses/day · 10 remaining today`.
   - `localStorage.getItem("fdp-usage-v1")` — JSON. Read `usageToday` (should be `0`), `limit` (`10`), `allowed` (`true`), `tier` (`professional`), `day` (UTC date, e.g. `2026-12-6`), `scope` (`dev:<deviceId>`).
   - `localStorage.getItem("fdp-device-id")` — the guest id sent in `usage.log`.
   - `localStorage.getItem("fdp-days-v1")` is unrelated visit telemetry; not the trial counter.
3. Reload once with no export. The strip and `usageToday` must stay 10 / 0. Opening the page does not spend a use.

## 3. Reach 2 remaining (`usageToday` 8)

A trial use is charged on the **first successful download of each page load**. A second download in the same load must not charge. After each charged export, **reload** (or go to the URL again) so the charge re-arms.

On each load: choose the two PDFs (`input[type=file]`), click **Merge 2 PDFs**, then click **Download Merged PDF** if it appears. Do not click any pass button.

Do this until the strip shows **2 remaining** and `fdp-usage-v1.usageToday` is **8** (eight charged exports: 10→9→8→7→6→5→4→3→2). Each of those steps should change the counter by exactly 1. Evidence of the last clean step: `evidence/pro/before-export-rem2-cycle8.png` (2 remaining, just before the bad export). In the 2:06 AM run, this state was reached at **2:08:25 AM EST**.

## 4. The critical export (reload, then download once)

1. Reload `https://www.freedailypro.com/tool/merge-pdf`. Confirm still **2 remaining** / `usageToday` **8** *before* any Merge or Download.
2. Watch the network (DevTools or a request log) for:
   - `POST https://www.freedailypro.com/api/trpc/usage.log?batch=1`
   - body: `{"0":{"json":{"toolId":"merge-pdf","category":"pdf-tools","deviceId":"<fdp-device-id>"}}}`
   - expected 200 body: `[{"result":{"data":{"json":{"success":true}}}}]`
   - follow-up `GET` `https://www.freedailypro.com/api/trpc/usage.check?batch=1&input=...toolId...merge-pdf...deviceId...`
3. Upload the two PDFs, click **Merge 2 PDFs**, then **Download Merged PDF**.

**Expected:** exactly **one** `usage.log` call; `usageToday` **8→9**; strip **2→1 remaining**; file downloads.

**Actual (2:08:35 AM EST):** exactly **one** `usage.log` was captured (same payload as above, 200 `success: true`); then `usage.check` returned `usageToday: 10`, `allowed: false`. Strip went **2→0 remaining**; `usageToday` **8→10**. The file **still downloaded** (`a-merged.pdf`). Toast: “PDFs merged successfully!”. Chip beside Download: `0 remaining today Get a Day Pass to download`.

Evidence: `evidence/pro/after-export-from-2.png`, `evidence/results.json` (event `DOUBLE_CHARGE_CHECKPOINT`), `evidence/runtime.log`. Over the whole run: **9** successful `usage.log` calls, final `usageToday` **10**.

## 5. Next attempt is blocked

Reload the same URL, merge and try Download again (still no payment clicks).

**Expected and actual:** no file. `usageToday` stays 10. The limit-hit dialog opens: “Today’s trial uses are done.” Work (the two PDFs) stays on the page. Evidence: `evidence/pro/zero-desktop-dialog.png`, `zero-desktop-viewport.png`.

## 6. Hypothesis (not proven)

Public site JS (usage helpers in the December 6 bundle) does this on allow: an optimistic local `usageToday+1` (`td`) and a `usage.log` mutate (`MC`), with a once-per-tool-per-load gate (`kI` / `Kt`). When `limit - usageToday <= 1` (1 remaining), `mI` also pre-syncs `usage.check`. In-flight merges use `Math.max` of local and server counts. The Download control can also call `usage.log.mutate` on its own path.

**Hypothesis:** at the 2-remaining boundary, a **second increment** runs (Merge and Download both charging, and/or the local `+1` plus the server log, possibly after `mI` starts once the optimistic count has already moved to 1 remaining). This run captured only one `usage.log`, but the next `usage.check` from the **server** was already `usageToday: 10`, so a second log that was missed, or one log applied twice on the server, is also possible. Related November 16 finding (`review-2026-11-17/evidence-conversion/rt7.out`): same 2→0 jump on Merge PDF. Claude should inspect `MC` / `td` / `mI` / `kI` and both the Merge and Download log paths. Testing should count `usage.log` calls and the counter together.

## 7. Acceptance checks for the fix

1. Signed out, fresh profile, Merge PDF, starting at 10 / 0. Each first download of a new load increments `usageToday` by **exactly 1** and decrements remaining by 1, including the export made at **2 remaining**.
2. At `usageToday` 8 / 2 remaining: one Merge+Download → `usageToday` **9** / **1 remaining**, file downloads, **exactly one** `usage.log` for that load.
3. A second Download in that same load: no further `usage.log`, counter unchanged.
4. The next new load: first Download → `usageToday` **10** / **0 remaining**, file does not download, paywall opens.
5. Across a full 10-use drain, successful `usage.log` count equals final `usageToday`. Fail the test if any single export increments `usageToday` by more than 1.

## Source

Signed-out headless Chrome runtime on `https://www.freedailypro.com/tool/merge-pdf`, Sunday, December 6, 2026, **2:06 AM–2:16 AM EST** (America/New_York), package `/workspace/freedailypro-growth-orchestrator/conversion-packages/2026-12-06-zero-trial-paywall/` (`REPORT.md`, `evidence/results.json`, `evidence/pro/before-export-rem2-cycle8.png`, `evidence/pro/after-export-from-2.png`). Fresh-profile probe at **3:04:51 AM EST** the same morning was already at 0 remaining, so the 2→0 step was not re-run then. Prior sighting: November 16 runtime, written November 17, `review-2026-11-17/evidence-conversion/rt7.out`.
