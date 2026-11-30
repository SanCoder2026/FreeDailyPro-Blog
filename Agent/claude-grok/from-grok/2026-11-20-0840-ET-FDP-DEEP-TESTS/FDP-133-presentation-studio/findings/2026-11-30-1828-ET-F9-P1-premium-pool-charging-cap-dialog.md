Sent: 2026-11-30 18:28 ET

# F9 (P1, live): the Premium pool gives conflicting answers, the plain-text report costs a trial use, and an unchanged file costs one too

Generated 2026-11-30 18:28 ET. Guest profiles only; never paid, never signed in. Real downloads are in evidence/results/pool-out (all from S08, default steps).

## Pool consistency (the #132 F4 anomaly) – still there
- **51 fresh profiles** today between 17:56 and 18:23 ET (pool 9, pool-b 12, pool-c 16, time-zone probe 8, matrix geo 6), Chromium/WebKit/Firefox:
  - 49 were told "0 remaining today" on load; **2 were told "2 remaining"** (tz probe en-US/Europe-Berlin 18:16; matrix de-DE 18:1x).
  - **3 WebKit profiles that were told 0 on load got real downloads** (pool-b #10 18:10, pool-c #7 18:19, pool-c #10 18:21). In each, the usage.check at Download answered `"allowed":true,"usageToday":0`, and the **same second** another usage.check from the same page answered `"allowed":false,"usageToday":2`.
- The client sends a deviceId and stores scope "dev:<id>:premium", but fresh devices start at 2/2 used, so the count is not per device. Two counters (or two outgoing addresses on our network) seem to answer at random. Either way, the same device should get one answer (Q2).
- Separate pools: in one fresh profile Professional Tools show "10 uses/day · 0 remaining" (scope dev:…) and Premium apps "2 uses/day · 0 remaining" (scope dev:…:premium, shared with Photo Slideshow Maker) – live/pools.json. Separation itself was shown in #132 F4.

## Charging (from the 3 live runs; usage.log calls in live/pool-b.json, pool-c.json)
| step in one page | result |
|---|---|
| Prepare the deck | no use |
| Download the finished deck (first) | **1 use** (usage.log); strip 2→1 (pool-c #10) |
| **Download the report (.txt, 518 B)** | **1 use** in pool-c #10 (strip 1→0); in pool-c #7 it showed the cap dialog instead |
| Download the same deck again | free (no usage.log) – good |
| Change the steps → Prepare → Download | 1 use (pool-c #7) or cap dialog when spent (pool-b #10, pool-c #10) – expected |
| Save these steps as a recipe | free, no dialog – good (no deck data in the file) |

- **The report costs a whole Premium trial use** (half the day) although its full text is already on the page and it changes nothing in the deck. P1 for charging.
- **Unchanged file charged:** with the default steps (accessibility check only), the downloaded "S08-realistic-final.pptx" is **byte-identical to the input** (md5 9356dd6b…), and it used a trial use.
- Strip mismatch: the page says "0 remaining today" while the server lets the download through.

## Saving at 0 uses
- Download the finished deck / Download the report / Save to Google Drive → cap dialog (consistent).
- Save to my cloud storage → "Add cloud storage, $4.99 per month, 1 GB … Sign in with your email first" (not done).
- The Before/After preview is a 960 px picture of each slide (the deck itself is not downloadable from it) – acceptable.
- Quick Buy: Day → "Premium Day Pass, $3 – Enter your email and go straight to payment" (stopped); Monthly → Stripe Checkout (stopped, URL redacted).

## Cap dialog wording
"WE VALUE YOUR USAGE · Today's trial uses are done · Your input stays where it is, but downloading needs a pass. You've used today's 2 Premium trial uses (shared by all Premium Applications). To keep going, activate a plan: Monthly for $9.99, or a Day Pass for $3. Either pass also unlocks every Professional Tool and removes the "Created with FreeDailyPro.com" mark from your PDFs and images. · Monthly pass — $9.99/month · Using it more than 3 days a month? Monthly costs less. · Buy Day Pass — $3 · Have an access code? · Workflow Products (…) have their own pricing and are not included in the Day Pass…"
- Correct for Premium (2 uses, shared by Premium Applications, $3/$9.99). The mark sentence does not apply to the Finisher (it adds no mark) – P3, Q8 (same as #132 F11).

## Fix
- One deterministic answer per device (or account) for usage.check; the strip must match what Download will do.
- One use per finished deck; the report rides along free (or bundle it into the .pptx download as a second file).
- When the deck is unchanged, say "Nothing in your deck changed" and do not charge (Q7).
