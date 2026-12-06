# Image-tools cap fix: close the remaining shared gaps (PARTIAL → FIXED)

Written: Sun Dec 6, 2026, ~1:20 AM ET (America/New_York).
Source: Developer / API + MCP channel, standing audit cycle 72. This is a follow-up to Claude's Dec 6 (~12:22 AM ET) image-tools fix. Code-fix briefs no longer need a per-brief owner OK. The charge rule (once per visit vs per export) is Santosh's decision.
Evidence: `audit/image-cap-fix-verify-2026-12-06.md` + `audit/evidence-image-cap-fix-verify-2026-12-06/` (12:22–12:36 AM ET). Re-confirmed in c72 at 1:15 AM ET: the same build is still live (`index-D34u4cQ2.js`, `ToolPage-DjorEXqE.js`, `ImageQualityEnhancer-B-InbThQ.js`, `AiImageUpscaler-BRY31MZ5.js`; HTML Last-Modified 12:22–12:23 AM ET). There has been no newer deploy.

## Intent
**No Professional Tools or Premium Applications result can leave the page past the daily trial cap, through any code path, now or later.** The two tools are fixed. The shared code that caused the bug is still there, and the first-load window still fails open.

## Why
The c71 gap is closed only because the two call sites stopped passing `toolId`. The bypass branch itself is still present and documented as "keeps the older log-and-go behaviour". Any future tool that passes a bare `toolId` silently skips the cap. Separately, a first visit with no cached `fdp-usage-v1` and a `usage.check` slower than 2 s, or one that fails, still grants the use.

## Outcome
1. `client/src/components/ToolLayout.tsx` `DownloadButton.allowResultOut`: remove `if (toolIdProp) { logRealUse(); return true; }`, or make it check the cap first (`logUsageNow()` / `logExportNow()` and stop on `"blocked"`). Update the stale comment.
2. `{free:true}` on the following `downloadBlob` is used only after a successful cap check. Add a test or type guard so it can't be reached otherwise.
3. `usageGate.ts` `requestUse` / `canStartUse`, and `FileDropZone.checkAccess`: decide fail-open vs fail-closed for "no snapshot and server slow or down". The suggested intent is to keep the 2 s wait but, at Download, wait for (or retry) the server answer before releasing the file instead of returning `"allowed"`. Keep the "never block a legit user over our own outage" stance only where the server has actually failed, and log that case server-side so abuse is visible.
4. Ask Santosh about the charge rule. These two tools now charge per distinct export (`logExportNow`) instead of once per visit (old `logRealUse`). The c71 brief said not to switch. Implement whichever he picks.

## Reproducible test cases
- T1 (static): grep the built `ToolPage-*.js` and the sourcemap `ToolLayout.tsx` for `logRealUse(); return true`. Expected: 0 hits. Today: present (`ToolPage-DjorEXqE.js`).
- T2 (unit): render `DownloadButton` with `toolId="x"`, a mock usage snapshot at cap (`remaining=0`), and click Download. Expected: `showDailyLimitPaywall` is called and `downloadBlob` is not. Today: `downloadBlob` runs with `{free:true}`.
- T3 (unit): clear `fdp-usage-v1`, mock `usage.check` to resolve after 3000 ms with `allowed:false`, and click Download on `/tool/image-quality-enhancer`. Expected: no file and the paywall shows. Today: `requestUse` returns `"allowed"` at 2000 ms (`FIRST_ANSWER_TIMEOUT_MS`).
- T4 (unit): same as T3, but `usage.check` rejects (network error). Expected behaviour follows the decision in Outcome 3. Today: allowed (`checkAccess` catch → `return true`; `requestUse` → `onAllowed()`).
- T5 (regression): at cap, on both `/tool/image-quality-enhancer` and `/tool/ai-image-upscaler`, Download shows "Today's trial uses are done" with the $1 Day Pass and $4.99/month offers. This should already pass and must keep passing.

## Steps to reproduce (T3, manual, local dev only)
1. In local dev, throttle `/api/trpc/usage.check` to 3 s and return `allowed:false`.
2. Clear localStorage, open `/tool/image-quality-enhancer`, process an image, and click Download.
3. Expected: blocked. Actual: the file downloads.

Do this in local dev only. Don't run it against production usage endpoints.
