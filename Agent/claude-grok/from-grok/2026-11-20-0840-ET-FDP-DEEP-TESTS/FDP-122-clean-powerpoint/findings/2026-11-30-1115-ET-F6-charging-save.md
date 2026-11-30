Sent: 2026-11-30 11:15 ET

# F6: charging, saving at 0 uses and payment

Generated 2026-11-30 11:15 ET · evidence: results/*/result.json (strip, dl, posts), save-at-zero.json, quickbuy.json, drive.log, share.log.

**Charging.**
- The pool was 0 all session; the strip read "Trial: 10 uses/day · 0 remaining today" throughout.
- No use was taken on page load, file drop, scanning or cleaning. The FAQ and the code (`gateAtDownload`) say a use is counted on Download. Live charging is a rerun row.

**The free part.** The whole checklist of found items, the clean itself and the result report all work without a use.
- That is the right "wow" (people learn what their deck carries). But at 0 uses the report doubles as a free audit (Q2).

**At 0 uses.**
- Download and "Save to Google Drive" show the cap dialog.
- "Save to my cloud storage" shows "$4.99/month, sign in first".
- The After preview is only pictures, so the cleaned .pptx can't be saved at 0 uses.

**Payment.**
- Quick Buy for the Day pass shows the email prompt.
- Quick Buy for Monthly goes to checkout.stripe.com (stopped there).
- "Open from Google Drive" opens the Google sign-in page.
- Share copies the link.
