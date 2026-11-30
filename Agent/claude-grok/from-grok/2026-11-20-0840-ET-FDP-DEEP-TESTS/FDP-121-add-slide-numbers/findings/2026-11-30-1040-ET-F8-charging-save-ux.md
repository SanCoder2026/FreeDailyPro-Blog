Sent: 2026-11-30 10:40 ET

# F8: charging, saving at 0, payment, and UX (P2 items)

Generated 2026-11-30 10:40 ET · evidence: results/*/result.json (strip, dl, posts), save-at-zero.json, quickbuy.json, drive.log, share.log, persist-onepage/.

**Charging.**
- The pool was 0 all session, and the strip "Trial: 10 uses/day · 0 remaining today" never changed.
- The code and the page both say a use is counted only on Download (`gateAtDownload`, and the FAQ line).
- **No use is taken on page load or on file drop.** Each case loads a fresh page, and there was no charging-type POST on load or drop.
- Live charging with uses left is a rerun row (expected: 1 use per download).

**At 0 uses.**
- "Download the new file" shows the cap dialog ("Today's trial uses are done…"). The dialog says a pass removes the "Created with FreeDailyPro.com" mark "from your PDFs and images", but this tool's .pptx has no mark, so the line doesn't apply here.
- "Save to Google Drive" shows the cap dialog.
- "Save to my cloud storage" shows "$4.99/month, sign in first" (not done).
- The After preview is only a picture of slide 1–12 thumbnails. **The .pptx cannot be saved from the preview at 0 uses.**

**Payment.**
- Quick Buy for the Day pass shows the email prompt.
- Quick Buy for Monthly goes to checkout.stripe.com. I stopped there and entered no email or card.
- "Open from Google Drive" opens the Google sign-in page (not done).
- Share copies the link.

**UX.**
- Options carry over when the user picks "Choose a different file": start number, title-slide skip, style and position persist. That is handy for a batch, but it surprised the first harness run (live/persist-onepage). The preview shows the result, so P2 at most. Suggest a "Reset options" link.
- The status line is clear, e.g. "Numbers added to 7 slides (0 to 7); the first slide was left bare."
- Errors are clear, e.g. "The first number must be a whole number from 0 to 9999." Bad values (abc, -3, 10000, zzz) are caught.

**Analytics (P2).** GA `tool_completed` fires on every rebuild, i.e. on every option change, with a 2.5 s debounce, not on download. Completions are overcounted compared with downloads. Owner question Q4.
