Sent: 2026-12-06 03:21 ET

Sent: 2026-12-06 02:19 ET

# REPORT: Trial-to-pay path at 0 trial uses

Read-only conversion review. Written Sunday, December 6, 2026, America/New_York (EST). Signed out. Fresh headless Chrome on the box. Nothing was published, sent, charged, committed, or pushed. No site, repo, Stripe, or account writes.

**Not clicked:** Monthly, Day Pass, Quick Buy, Continue to payment, or any other checkout control. No email was typed. No Stripe session was created.

**Tools:** Professional — `https://www.freedailypro.com/tool/merge-pdf`. Premium — `https://www.freedailypro.com/tool/sign-pdf` (Resume Builder was opened only to confirm the Premium pool was already at 0).

**Requirements:** `REQUIREMENTS.md` in this folder. Sticky trial-uses bar is held and is only referenced: `/workspace/freedailypro-growth-orchestrator/conversion-packages/2026-12-06-week-plan/SPEC-sticky-trial-bar.md`.

**Evidence:** `evidence/` (index in `evidence/KEY.md`). Scripts used for the runtime pass are `zero_trial_runtime.py` and `zero_trial_followup.py` in this folder.

## Method

- Fresh Chromium profiles, `America/New_York`, viewport 1366×900 and 390×844, signed out.
- Professional: confirm that opening and reloading does not spend a trial use; first Download of a load spends 1; a second Download in the same load spends 0; then reload and Download until 0. Log `localStorage.fdp-usage-v1` and `POST /api/trpc/usage.log` on every cycle. Extra screenshots when remaining is 2, and at 0.
- Premium: intended the same on the 2-use pool. This box already had that pool at 0 on two fresh device IDs, so the 2→1→0 Premium path could not be re-run. The paywall at 0 was still opened by placing a signature and clicking Download Signed PDF.
- After the paywall: Escape (not a payment click) to check that work remains. Transfer storage state to a 390px context and open the paywall again. Measure ad boxes against dialog and button boxes.
- Day Pass / Monthly / Continue to payment were not opened in this run. The email-step description cites the December 6, 2026 week-plan runtime (about 12:29 AM EST).

Runtime window: **2:06 AM to 2:16 AM EST**, Sunday, December 6, 2026.

## 1. Professional Tools — Merge PDF

### Metering (fresh profile, deviceId `9f50d212-…`, started at 10 remaining, `usageToday` 0)

| Step | Remaining / `usageToday` | Download | Notes |
|---|---|---|---|
| Open, then reload, no export | 10 / 0 | — | Opening and reloading do not spend a trial use |
| First export of the load | 9 / 1 | `a-merged.pdf` | Charged 1 |
| Second export, same load | 9 / 1 | `a-merged.pdf` | Not charged |
| Reload+export cycles while remaining was 9…3 | 8…2 / 2…8 | `a-merged.pdf` each time | Each cycle charged 1 |
| Reload+export at **2 remaining** | **0 / 10** | **`a-merged.pdf` still produced** | **Charged 2. Reproduced.** |
| Next reload+export at 0 | 0 / 10 | No download | Paywall opens. Gate holds. |

Shared pool confirmed: after this, `/tool/split-pdf` also showed `Trial: 10 uses/day · 0 remaining today`.

### End-of-pool double charge (2→0) — reproduced

This is the November 16 finding (written up November 17 on Merge PDF, `rt7.out`). It happened again in this run, cycle 8, at **2:08:35 AM EST**.

- Before the export: remaining **2**, `usageToday` **8**.
- After: remaining **0**, `usageToday` **10**. Delta **2**.
- The merged file **did download**. The success toast said "PDFs merged successfully!". The page then showed `0 remaining today Get a Day Pass to download` beside Download.
- Network: **one** `POST /api/trpc/usage.log?batch=1` for this export (`toolId: merge-pdf`), response `{"success":true}`. Then `usage.check` returned `usageToday: 10`, `allowed: false`.
- Over the whole Professional run there were **9** successful `usage.log` calls and a final `usageToday` of **10**. Nine charged exports should have ended at 9 if each increment were 1.

The visitor never sees "1 remaining". They get the file on the export that jumps from 2 to 0, and they hit the paywall on the following attempt.

Screenshots: `evidence/pro/before-export-rem2-cycle8.png`, `evidence/pro/after-export-from-2.png`. Network: `evidence/results.json`.

This run does not prove a second client `usage.log` call (only one was captured for that export). It does prove the counter advanced by 2 on that one successful export. Claude should inspect the server increment and any merge+download double path.

### What appears at 0 — dialog (desktop and 390px)

Exact dialog text, **2:09:12 AM EST**, `evidence/pro/zero-desktop-dialog.txt` and `zero-desktop-dialog.png`. Mobile matched, `zero-mobile-dialog.txt`.

> WE VALUE YOUR USAGE
> Today's trial uses are done
>
> Your input stays where it is, but downloading needs a pass. You've used today's 10 trial uses (shared by all Professional Tools). Activate a plan to continue: Monthly for $4.99 gives unlimited use, or a Day Pass for $1 covers 24 hours. Either pass removes the “Created with FreeDailyPro.com” mark from your PDFs and images.
>
> Monthly pass — $4.99/month
> Using it more than 4 days a month? Monthly costs less.
> Buy Day Pass — $1
> Have an access code?
>
> Workflow Products (Book Writing Toolbox, Event Suite, Seller Studio, Legal Production Desk, File Conversion Studio, Brand Studio, Landlord Desk, Document Operations Desk, Print & Publication Studio, Freelancer Desk and HR Desk) have their own pricing and are not included in the Day Pass or the monthly plan.
>
> Compare plans
> Not today? Tell us why (optional, anonymous)
> Not now
> Close

Buttons, in order: Monthly pass — $4.99/month (primary); Buy Day Pass — $1; Have an access code?; Compare plans; survey; Not now; Close.

Downloads are blocked on the attempt after the pool reaches 0. The attempt that jumped 2→0 was **not** blocked.

### In-page message, work kept, and a Day-pass-first chip

Behind the dialog, `a.pdf` and `b.pdf` and the page previews were still there (`zero-desktop-viewport.png`). After Escape, the dialog closed and the work stayed (`zero-after-escape.png`). Repeat Download re-opened the same paywall.

After a **blocked** download, an in-page banner is shown in the hero strip (`zero-inline-cap-message.png`, 2:13:47 AM EST):

> Today's trial uses are used up, so downloading was not done. Your input is still here and nothing was lost. Trial uses start again at midnight UTC, or see the pass options.

That banner was **not** present on a fresh load of Merge PDF when the pool was already at 0, before another blocked download (`zero-page-top.png`). The reset time therefore lives outside the dialog, and only after the visitor tries Download again.

Beside Download, a chip reads **`0 remaining today Get a Day Pass to download`**. That is Day-pass-first, which fights the Monthly-first dialog.

The usage strip at 0 still says **`Ad-free unlimited use, $1 day pass`** and **`Ads-free unlimited usage, $4.99 monthly pass`**.

## 2. Premium Applications — Sign PDF

### Pool already at 0 on this box

A new profile opened Sign PDF at **2:10:14 AM EST** already at `Trial: 2 uses/day · 0 remaining today` (`usageToday` 2, `allowed` false, scope `…:premium`). A second fresh deviceId was the same. Resume Builder also showed 0 remaining. This run sent **no** `usage.log` for any Premium tool.

That is consistent with server-side metering that is not only keyed by the local `deviceId` (for example a shared network address), and/or with other signed-out tests from this box earlier in the day. It is **not** evidence that the Professional and Premium pools were merged: this run never logged a Premium use, and November 17 had found the pools separate. Because the Premium pool was already at 0, the **2→1→0 Premium path was not re-tested**.

The Professional 2→0 path above was measured on a profile that started at 10.

### What appears at 0 — dialog (desktop and 390px)

After a signature was placed, Download Signed PDF did not produce a file. The paywall opened. Exact text, **2:16:16 AM EST**, `evidence/premium/zero-desktop-v2-dialog.txt` and `zero-desktop-v2-dialog.png`. Mobile matched.

> WE VALUE YOUR USAGE
> Today's trial uses are done
>
> Your input stays where it is, but downloading needs a pass. You've used today's 2 Premium trial uses (shared by all Premium Applications). To keep going, activate a plan: Monthly for $9.99, or a Day Pass for $3. Either pass also unlocks every Professional Tool and removes the “Created with FreeDailyPro.com” mark from your PDFs and images.
>
> Monthly pass — $9.99/month
> Using it more than 3 days a month? Monthly costs less.
> Buy Day Pass — $3
> Have an access code?
>
> Workflow Products (…11 names…) have their own pricing and are not included in the Day Pass or the monthly plan.
>
> Not today? Tell us why (optional, anonymous)
> Not now
> Close

Buttons: Monthly pass — $9.99/month (primary); Buy Day Pass — $3; Have an access code?; survey; Not now; Close. **No "Compare plans"** on the Premium dialog.

The Premium dialog does **not** say "unlimited" (the Professional dialog does). It also does not say when uses reset.

Work stayed on the page behind the dialog (preview + Download Signed PDF). After Escape, the in-page banner was the same midnight UTC / work-kept message as on Merge PDF (`zero-after-escape-v2-body.txt`).

If Download is clicked before a signature is placed, the page shows a validation error ("Place all fields on the page first") and **does not** open the paywall. At 0, a visitor can think the tool is broken rather than that a pass is required.

## 3. Ads around the paywall

On every paywall capture (Professional desktop, Professional mobile, Premium desktop, Premium mobile) the measured overlap between ad boxes and paywall buttons was **empty**. No ad covered a paywall button in this run.

Visible filled AdSense units on those paywall frames were also **0**. Headless Chrome often does not fill AdSense, so this does **not** prove that a live filled unit never covers the buttons. A Sign PDF load in this same run *without* the dialog had 3 visible ad-related boxes, still with no overlap, which only shows that ad tags can be present on the tool page.

On mobile, the paywall is large; Download (and on Sign PDF, Start Over) remains visible under the dialog. That is not an ad covering a button, but it is easy to tap Download again, which re-opens the paywall. The Feedback chip and, on Sign PDF, a YouTube thumbnail with the words "SIGN A PDF FREE ONLINE" also sit near or under the dialog. Ads should stay, with reserved space and no layout shift, and must never cover the paywall buttons.

## 4. Email-step friction (not re-opened today)

Cited from the December 6, 2026 week-plan runtime, about 12:29 AM EST, signed out, no email typed, no Stripe session in that pass for Day Pass:

- Professional Day Pass ($1) and Premium Day Pass ($3) open: "Enter your email and go straight to payment. Your access is tied to this email, and you can sign in with it later using a link we send." Buttons: Email, Continue to payment.
- Monthly, in public JS, goes toward Stripe Checkout without that site email modal. That Monthly path was not clicked today, so that this run would create no Stripe session.

The visitor who picks Day Pass at 0 therefore has an extra step before payment. Decision N5 (whether to keep that step) is still open. `REQUIREMENTS.md` records the friction and does not change the policy.

## 5. Gaps versus what the visitor should see

| Should see | Live on December 6, 2026, 2:06–2:16 AM EST |
|---|---|
| Today's trial uses are done | Yes, dialog heading |
| When they reset | In-page only, and only after a blocked download. Not in the dialog. Not on first load at 0. ("midnight UTC") |
| Tier name | Yes: "Professional Tools" / "Premium Applications" and the shared pool |
| Prices, Monthly first | Yes: $4.99 then $1; $9.99 then $3. Beside Download, a Day-pass-first chip fights this |
| Workflow upsell with $29.99 / $49.99 and a 7-day trial | No. Long 11-name disclaimer, no price, no trial. "Compare plans" only on Professional |
| Work kept | Yes, in the dialog and in the in-page banner; confirmed after Escape |
| Email step before Day Pass | Still present as of 12:29 AM EST the same night; not re-clicked in this run |
| Ads stay, never cover paywall buttons, reserved space | No coverage in this headless run; fills were mostly absent, so live coverage is unproven |
| No "unlimited" / "ads-free" / "free tools" | Professional dialog says "unlimited use". Strip still says "Ad-free unlimited use" / "Ads-free unlimited usage". Sign PDF video thumbnail still says "FREE ONLINE" |
| One export spends one trial use, including at 2 remaining | **Failed.** 2→0 reproduced on Professional Tools; Premium 2→1→0 not re-tested |

## DONE / IN PROGRESS / BLOCKED

**DONE**

- Signed-out trial-to-pay capture at 0 for one Professional Tool (Merge PDF) and one Premium Application (Sign PDF), desktop and 390px.
- Exact paywall copy, buttons, and prices recorded. Downloads blocked at 0 (after the pool is already 0). Work kept after Escape. In-page midnight UTC banner recorded.
- End-of-pool double charge re-tested on Professional Tools and **reproduced** (2→0, one `usage.log` call, file still downloaded).
- Requirements written for the 0-trial-uses visitor, including email-step friction (cited, not re-clicked), ads, analytics events, and acceptance checks.
- Sticky trial-uses bar left held; only referenced.

**IN PROGRESS**

- None in this package. Implementation is for Claude after this document.

**BLOCKED**

- Premium 2→1→0 metering could not be re-tested: two fresh signed-out profiles on this box already had the Premium pool at 0, with no Premium `usage.log` from this run.
- Live filled-ad coverage of the paywall is unproven in headless Chrome (no fills on the paywall frames).
- Day Pass email modal and Monthly Stripe Checkout were not opened, by rule.
- Workflow checkout still sits behind sign-in and was not part of this pass.
- Stripe connector still needs a reconnect for any later earnings read.

## What Claude must do

1. **Fix the end-of-pool double charge** so one successful export spends exactly one trial use when 2 remain (2→1, not 2→0), and so `usageToday` matches the number of charged `usage.log` calls. Inspect why 9 successful logs became `usageToday` 10 on Merge PDF. Add a guard or test for increment > 1.
2. **Align the limit-hit dialog and the in-page cap banner with `REQUIREMENTS.md`:** say when trial uses reset in the dialog and on first load at 0; drop "unlimited" / "ads-free" from the dialog and the usage strip; keep Monthly first at the current prices; replace the 11-name Workflow paragraph with a short $29.99/month, 7-day trial line and "Compare plans" on both tiers; stop the Download chip from leading with only the Day Pass.
3. **Keep work in place and keep Download blocked at 0**, including after Escape and on a repeat Download. Consider showing the paywall (or the cap banner) at 0 even when a tool validation error also applies, so a Premium visitor is not left with only "Place all fields on the page first".
4. **Ads:** keep them; make sure no unit covers paywall buttons, Download, or the work; reserve space so a fill does not shift the dialog. Verify with filled units on desktop and ~390px. Auto ads should stay off the paywall surface.
5. **Add the funnel events** in `REQUIREMENTS.md` (`paywall_view`, `download_blocked_zero`, `trial_cap_inline_view`, `paywall_cta_click`, and a double-increment alert). Do not implement the held sticky trial-uses bar in this change.
6. Do not change prices. Do not create Stripe sessions in the course of the fix. Verify signed out on one Professional Tool and one Premium Application using the acceptance checks in `REQUIREMENTS.md`.

## Source

Signed-out headless Chrome runtime on FreeDailyPro, Sunday, December 6, 2026, 2:06 AM–2:16 AM EST (America/New_York), Professional Tool `/tool/merge-pdf` and Premium Application `/tool/sign-pdf`. Evidence under `/workspace/freedailypro-growth-orchestrator/conversion-packages/2026-12-06-zero-trial-paywall/evidence/`. Day Pass email-step wording cited from the December 6, 2026 week-plan runtime at about 12:29 AM EST, not re-clicked in this run. Double-charge history: November 16 runtime, written up November 17, `review-2026-11-17/evidence-conversion/rt7.out`.
