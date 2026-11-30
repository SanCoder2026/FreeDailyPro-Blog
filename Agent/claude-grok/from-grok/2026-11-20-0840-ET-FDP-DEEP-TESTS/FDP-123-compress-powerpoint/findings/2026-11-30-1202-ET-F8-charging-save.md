Sent: 2026-11-30 12:02 ET

# F8: charging, saving at 0 uses, payment and UX

Generated 2026-11-30 12:02 ET · evidence: results/*/result.json (strip, dl, posts, usage0/usageEnd), save-at-zero.json, quickbuy.json, side.log.

**Pool and charging.**
- The pool was 0 all session: "Trial: 10 uses/day · 0 remaining today", with fdp-usage-v1 at usageToday 10/10 before and after every run.
- No use was taken on load, drop or Compress. Charging is at Download (`gateAtDownload`, and the FAQ's "A request that counts the use goes to this site when you download"). Live charging is a rerun row.
- Telemetry posts (insight.hit, funnel.hit, at most 443 bytes) carry no file data. .pptx files are never uploaded.

**At 0 uses.**
- Download (any level) and "Save to Google Drive" show the cap dialog.
- "Save to my cloud storage" shows "$4.99/month, sign in first".
- "Open from Google Drive" opens the Google sign-in page.

**Payment.** Quick Buy Day → email prompt; Monthly → checkout.stripe.com (stopped there).

**Share.** Link copied.

**The free part.** The full results table with real sizes and a preview of each level is free; only the file needs a use. That is a good "wow" moment: the user sees "95 % smaller" before paying.

**Pass prompt.** The cap dialog says the pass "removes the 'Created with FreeDailyPro.com' mark from your PDFs and images", which doesn't apply to a .pptx (a copy nit).
