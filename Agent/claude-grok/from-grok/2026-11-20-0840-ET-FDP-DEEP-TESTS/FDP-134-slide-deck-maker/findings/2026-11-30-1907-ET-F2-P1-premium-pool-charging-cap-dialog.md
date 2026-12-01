Sent: 2026-11-30 19:08 ET

# F2 (P1, live): the Premium pool still answers at random; one download can use both trial uses; Google Drive is charged before sign-in and is not gated after the uses are spent

Generated 2026-11-30 19:07 ET. Guest profiles only. Never paid, never signed in, never entered an email or card. Real downloads are in evidence/results/pool-a-out, pool-b-out, wk/out and real-a/b/c/out. The wk and real-a/b/c downloads are byte-identical to their *sim* Blobs (md5 in result.json); the pool downloads are the status-update starter (37,147–37,150 B).

## Pool consistency (#132 F4 / #133 F9 anomaly): still there
- **Before the daily reset (18:32–18:59 ET), 33 fresh guest profiles** (main/engine/phone runs 8, pool-a 6, pool-b 6, Drive probe 6, side 1, matrix geo 6 shown below as one group, Chromium/WebKit/Firefox):
  - 30 were told "0 remaining today" on load; **3 were told "2 remaining"** (pool-a #5 Firefox 18:39, side run Chromium ≈18:51, matrix geo fr-FR ≈18:55).
  - **WebKit told 0 still got a real file** (wk run L01 18:5x: usage.check `allowed:true, usageToday:0` → usage.log → links.pptx 26,206 B = *sim* Blob) **or a charged Drive save** (pool-a #1, pool-b #1).
- **The pool resets at 19:00 ET (00:00 UTC).** The stored day label jumps from "2026-11-30" to "2026-12-1" (not zero-padded). After the reset, 6 fresh profiles: 5 told 2, **1 WebKit told 0** on its first load (real-b) and then 2 on the next load in the same profile.
- **Charging after the reset is not one use per download either.** pool-b #6–#8 (all three engines) are correct: 2→1→0. But **real-a (Chromium): one download, usageToday 0→2**; real-b (WebKit): one download 0→2; pool-a #5 (Firefox, before the reset): 0→2. Every case has exactly one usage.log call (live/real-*/result.json, pool-*.json).
- The client sends a deviceId and stores scope "dev:<id>:premium". Fresh devices start at "2 used" for most of the day, so the count is not really per device (Q2).

## Charging (usage.log calls, live/pool-*.json, wk/result.json)
| step in one page | result |
|---|---|
| Build the slides, open the preview (step 3) | **free** (no usage.log; the preview Blob is built at every edit) |
| Download the presentation (first) | 1 usage.log; strip 2→1 in pool-b #6–#8 and real-c. But in pool-a #5, real-a and real-b **one download moved it from 2 to 0** |
| Download the same deck again | free (pool-a #5, pool-b #6–#8): good |
| Change the title → preview → Download | 1 use (pool-b #6–#8: 1→0), then re-download free: good; cap dialog when already 0 |
| **Save to Google Drive** after the cap dialog (WebKit) | pool-a #1 and pool-b #1: usage.check flips to `allowed:true, usageToday:0`, **usage.log is sent (a trial use is spent)**, then the Google sign-in page opens. Nothing is saved without signing in. The strip shows "1 remaining today" |
| **Save to Google Drive in the same page after the uses are spent** (pool-b #6, #7, #8; Chromium, WebKit, Firefox; strip "0 remaining") | **no cap dialog and no usage.check**: the Google sign-in page opens straight away. Fresh profiles at 0 get the cap dialog (6 of 6). So once a page has had a use, Drive skips the gate. Whether the file then reaches Drive needs a sign-in (SIGNIN-NEEDED row). If it does, that is a real way to save at 0 uses (P1 under the Nov 21 owner rule) |
| Save to Google Drive with uses left (side run, strip "2 remaining") | opens Google sign-in straight away, no dialog |

- **A Drive save is charged before the user signs in to Google.** If they close the sign-in window, the use is gone and nothing was saved. P1 (charging).
- **One download used both trial uses** (pool-a #5). Either the counter is shared with another device/address, or the log counts twice. Same class as #133 F9.
- **WebKit got a real download while the strip said 0** (wk run L01: usage.check `allowed:true, usageToday:0` → usage.log → links.pptx 26,206 B, identical to the *sim* Blob). The strip went back to 0 straight after. This matches #133 F9, where 3 WebKit profiles got through.

## Saving at 0 uses
- Download the presentation → cap dialog (all 3 engines, phones too).
- Save to Google Drive → cap dialog in 6 of 6 fresh profiles (extra.json), except after the WebKit flip above.
- Save to my cloud storage → "Add cloud storage, $4.99 per month, 1 GB … Sign in with your email first" (stopped there).
- The step-3 preview shows every slide as a picture at 0 uses. The deck itself cannot be saved from it. Whether a full preview at 0 is fine is a pending owner question (Q3; owner rule of Nov 21).
- Quick Buy: Day → "Premium Day Pass, $3. Enter your email and go straight to payment" (stopped); Monthly → the page navigated away at once (the script stopped there; destination not recorded, no email or card entered).

## Cap dialog wording (same as #133)
"WE VALUE YOUR USAGE · Today's trial uses are done · Your input stays where it is, but downloading needs a pass. You've used today's 2 Premium trial uses (shared by all Premium Applications). To keep going, activate a plan: Monthly for $9.99, or a Day Pass for $3. Either pass also unlocks every Professional Tool and removes the "Created with FreeDailyPro.com" mark from your PDFs and images. · Monthly pass — $9.99/month · Using it more than 3 days a month? Monthly costs less. · Buy Day Pass — $3 · Have an access code? · Workflow Products (…) have their own pricing…"
- Right for Premium (2 uses, shared, $3/$9.99). "Your input stays where it is" is true until the page is reloaded; a reload loses everything (F4). The mark sentence does not apply here (no mark is added): P3, Q7.

## Fix
One deterministic usage answer per device or account, and the strip must match what Download will do. Charge a Drive save only after the file has been written to Drive (or after sign-in succeeds), and gate it the same way as Download every time. One usage.log = one use. Show the reset time in the user's zone (it is 7 PM ET, not midnight).
