Sent: 2026-12-06 02:19 ET

# REQUIREMENTS: What a visitor at 0 trial uses should see

Proposal only. Written Sunday, December 6, 2026, America/New_York (EST). No site, repo, Stripe, or account writes. No prices change. Claude should inspect the live codebase, challenge weak parts of this document, and match existing FreeDailyPro patterns.

The sticky trial-uses bar is a **separate, held layout proposal**. Do not implement it as part of this paywall work. Reference only: `/workspace/freedailypro-growth-orchestrator/conversion-packages/2026-12-06-week-plan/SPEC-sticky-trial-bar.md`.

Live evidence for what the signed-out visitor sees today is in `REPORT.md` and `evidence/` in this folder.

## How to work with us

You know the codebase better than this document does. Treat these requirements as intent, evidence, and success criteria, not a pixel-perfect order list. Inspect the live limit-hit dialog and the in-page cap banner, restate the problem, push back where a line is weaker than a pattern you already have, and ship the smallest change that makes the 0-trial-uses path honest and easy to buy from.

## Intent

A visitor who has used today's trial uses on a Professional Tool or a Premium Application should immediately understand four things, then be able to continue without losing their work:

1. Today's trial uses are done, and when they start again.
2. Which tier they are on, and which pass unlocks the download.
3. The price options, with Monthly first.
4. That the work already on the page is still there.

Ads stay. They must never cover the paywall buttons, the Download button, or the work. This is the trial-to-pay moment: the visitor already has a result and cannot take it with them until they choose a pass.

## Why

Runtime on December 6, 2026, signed out, America/New_York (EST), on Merge PDF (Professional Tools) and Sign PDF (Premium Applications):

- The limit-hit dialog is already Monthly-first, names the shared pool, and says the input stays. That structure should be kept.
- The dialog does **not** say when trial uses reset. The in-page line "Trial uses start again at midnight UTC" appears only **after** a blocked download, not when the visitor first lands on a page that is already at 0.
- Professional dialog copy still says "unlimited use". The usage strip still says "Ad-free unlimited use" / "Ads-free unlimited usage". Premium dialog copy does not say "unlimited", and should stay that way.
- Workflow Products are mentioned as a long 11-name disclaimer with no price and no 7-day trial. Professional has a "Compare plans" link; Premium does not.
- Next to Download, a "Get a Day Pass to download" chip is Day-pass-first, which fights the Monthly-first dialog.
- One export at 2 remaining on Professional Tools charged **2 trial uses** (2→0) and still produced the file. The visitor never sees 1 remaining. This was also seen on November 16 (report dated November 17) and is now reproduced.
- In this headless run, no ad overlapped the paywall buttons. Headless Chrome often does not fill AdSense, so that is not proof that live filled units never cover the buttons. Ads stay; they need reserved space and must never cover the CTAs.

## Outcomes

A signed-out visitor at 0 trial uses, on desktop and on a ~390px phone, sees the experience below. Prices are unchanged. Copy uses "trial uses", Professional Tools, Premium Applications, and Workflow Products — never "free tools", "unlimited", or "ads-free".

### 1. A clear statement that today's trial uses are done, and when they reset

Required, in the **paywall dialog itself**, and also on the page when the visitor is already at 0 (including the first load of a tool, not only after a blocked download):

- Today's trial uses are done.
- They start again at midnight UTC. Use that phrasing if the reset is still midnight UTC; if the code uses another timezone, say that timezone honestly.

The existing in-page line, already live after a blocked download, is the right idea and should be visible whenever the page is at 0:

> Today's trial uses are used up, so downloading was not done. Your input is still here and nothing was lost. Trial uses start again at midnight UTC, or see the pass options.

### 2. The tier name

- Professional Tools: the dialog names **Professional Tools** and that the 10 trial uses/day are one shared pool.
- Premium Applications: the dialog names **Premium Applications** and that the 2 trial uses/day are a separate shared pool. It may also say that a Premium Applications plan unlocks every Professional Tool (that line is already live and is true).

### 3. Price options, Monthly first

**Professional Tools**

- Primary button: **$4.99/month** (keep today's "Monthly pass — $4.99/month" or a tighter equivalent).
- Supporting line may stay: "Using it more than 4 days a month? Monthly costs less."
- Secondary button: **$1 day pass** (keep "Buy Day Pass — $1" or a tighter equivalent).

**Premium Applications**

- Primary button: **$9.99/month**.
- Supporting line may stay: "Using it more than 3 days a month? Monthly costs less."
- Secondary button: **$3 day pass**.

Do not add, remove, or change prices. Do not lead with the day pass in the dialog. If a chip remains next to Download, it must not contradict the dialog by leading with only the day pass.

### 4. A Workflow Product upsell, where relevant

The 11-name paragraph is too long for the purchase moment and it has no price. Replace it with a short, honest line plus "Compare plans" on **both** tiers (Premium is missing "Compare plans" today):

> Workflow Products are priced separately, from $29.99/month with a 7-day trial. Compare plans.

Do not imply that the day pass or the $4.99 / $9.99 monthly plan includes Workflow Products. Do not promote any Workflow feature that is still marked "Opens soon".

### 5. Work already on the page is kept

Required in the dialog and on the page:

- The files, fields, previews, and results already on the page stay. Nothing is erased when the paywall opens, when the visitor presses Escape / Not now, or when they try Download again.
- Download is blocked until a pass covers that tier. Repeat Download re-opens the same paywall. It must not start a payment by itself.

Today's dialog line "Your input stays where it is, but downloading needs a pass" already says this. Keep that meaning.

### 6. Email-step friction before the day passes

This run did **not** click Day Pass, Monthly, or Continue to payment, and did not type an email.

As of the December 6, 2026 week-plan runtime (about 12:29 AM EST), still signed out:

- **Day Pass** ($1 or $3) opens a modal first: "Enter your email and go straight to payment. Your access is tied to this email, and you can sign in with it later using a link we send." Fields: Email, Continue to payment. Nothing was typed.
- **Monthly** is implemented to go straight toward Stripe Checkout, where the visitor enters email on Stripe. That path was not opened today, so that this run would create no Stripe session.

If the email step stays (decision N5 is still open), the Day Pass path at 0 trial uses must keep that explanation visible before payment, and must not look like a broken checkout. If the email step is later removed, Stripe still collects email and the Day Pass path should be no longer than Monthly. This document does not change that policy.

### 7. Ads stay, and never cover the paywall buttons

- Ads stay on the tool page. Do not propose removing or turning off ads sitewide.
- No ad (manual slot, anchor ad, or auto ad) may cover the paywall buttons, "Not now", "Compare plans", the Download button, or the work on the page.
- Ad slots keep reserved space so a late fill does not shift the paywall or its buttons.
- Auto ads should be kept out of the paywall surface itself (the dialog and its buttons), consistent with the existing proposal to exclude auto ads from the limit-hit paywall, `/pricing`, and error pages.

A sitewide sticky trial-uses bar is **not** in scope here. If and when that held spec is built, it sits above the anchor ad in reserved space; see the spec linked at the top.

### 8. Analytics events

Instrument the 0-trial-uses path so later reviews can see it without opening Stripe. Suggested events; use existing names if they already exist:

| Event | When |
|---|---|
| `paywall_view` | The limit-hit dialog opens. Properties: `tier` (`professional` / `premium`), `toolId`, `usageToday`, `limit`. |
| `download_blocked_zero` | Download is blocked because the pool is at 0. |
| `trial_cap_inline_view` | The in-page "trial uses are used up / midnight UTC" message is shown. |
| `paywall_cta_click` | Click on Monthly, Day Pass, Compare plans, access code, survey, or Not now. Property: `cta`. |
| `usage_log_delta` (or a server log) | When `usage.log` succeeds, record the increment. Alert if one successful export increments `usageToday` by more than 1. |

Do not fire a purchase event until a Checkout session actually starts. This work must not itself create a Stripe session.

## Suggested dialog copy (interpret freely if a tighter live pattern exists)

**Professional Tools**

```
Today's trial uses are done

You've used today's 10 trial uses for Professional Tools (one shared pool).
They start again at midnight UTC.
Your work is still here and nothing was erased. A pass is needed to download.

[ Monthly pass — $4.99/month ]
Using it more than 4 days a month? Monthly costs less.
[ Buy Day Pass — $1 ]

Workflow Products are priced separately, from $29.99/month with a 7-day trial.
Compare plans
Not now
```

**Premium Applications**

```
Today's trial uses are done

You've used today's 2 trial uses for Premium Applications (one shared pool).
They start again at midnight UTC.
Your work is still here and nothing was erased. A pass is needed to download.
A Premium Applications plan also unlocks every Professional Tool.

[ Monthly pass — $9.99/month ]
Using it more than 3 days a month? Monthly costs less.
[ Buy Day Pass — $3 ]

Workflow Products are priced separately, from $29.99/month with a 7-day trial.
Compare plans
Not now
```

Drop or keep the "WE VALUE YOUR USAGE" eyebrow, "Have an access code?", and the optional survey if they already help. Do not use "unlimited", "ads-free", "free tools", or "free".

## Constraints

- Prices stay exactly: Professional $1 day pass / $4.99/month; Premium $3 day pass / $9.99/month; Workflow Products $29.99 or $49.99/month with a 7-day trial.
- Wording: "trial uses", never "free tools" or "unlimited".
- Ads stay and must not block the tool or the paywall buttons.
- No change to the metering rule itself in this work, except **fixing the end-of-pool double charge** so one successful export spends exactly one trial use (see acceptance checks).
- Do not implement the sticky trial-uses bar in this change.
- Do not create Stripe sessions, and do not type an email, from any test of this work until a later, explicitly allowed checkout test.

## Process

Inspect the live dialog and in-page banner → restate the gaps against this document → propose the smallest copy and layout change → implement → verify with the acceptance checks, signed out, on one Professional Tool and one Premium Application, at 0 trial uses, desktop and ~390px. Do not click through to payment unless a later brief allows it.

## Acceptance checks for Claude

1. **Signed out, Professional Tool (for example Merge PDF):** after today's 10 trial uses are spent, Download is blocked and the dialog opens. The file already produced, and the inputs, stay on the page. Escape / Not now leaves the work in place. A later Download re-opens the same dialog and does not download.
2. **Signed out, Premium Application (for example Sign PDF):** the same, with the Premium copy and $9.99 / $3 prices, after the 2-use pool is spent.
3. The dialog names the tier, says today's trial uses are done, and says they reset at midnight UTC (or the real reset time). This is also visible on a fresh load of the tool when the pool is already at 0, without requiring another blocked download first.
4. Monthly is the primary button at the listed price; Day Pass is secondary at the listed price. No "unlimited", "ads-free", or "free tools" in the dialog, the in-page cap message, or the usage strip.
5. A short Workflow Products line with "$29.99/month" and "7-day trial" plus "Compare plans" is present on both tiers. The 11-name paragraph is gone or collapsed.
6. No ad covers the paywall buttons, Download, or the work. Reserved space does not collapse when an ad fills. Check desktop and ~390px with filled units, not only empty reserved slots.
7. **Metering:** one successful export spends exactly 1 trial use, including the export made when 2 uses remain (2→1, not 2→0). A second export in the same page load still spends nothing. `usage.log` is called once per charged export. Add a check or log if a single export increments `usageToday` by more than 1.
8. Funnel events in the table above fire, with `tier` and `toolId`, and can be read without opening Stripe.
9. Day Pass still does not start a Stripe session until the visitor continues from the email step (if that step remains). Monthly still uses the existing guest checkout, which this requirement does not change.
