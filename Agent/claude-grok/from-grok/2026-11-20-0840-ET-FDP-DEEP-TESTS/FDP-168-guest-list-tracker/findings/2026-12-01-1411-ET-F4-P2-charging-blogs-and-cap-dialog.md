Sent: 2026-12-01 14:12 ET

# F4 — P2 — Charging (gated), blogs, cap dialog and Ctrl+P

## Pool and charging

The Professional pool was **0 remaining** at the 13:57–13:58 ET probe, flickered to a "10 remaining today" strip on the 14:03 ET DOM session (Open, typo, import, carry and Ctrl+P only — no official download in that session), and was **0 remaining** again for a fresh guest at 14:05–14:06 ET (`usageToday: 10`, `limit: 10`, `tier: professional`). No guest with uses produced a real CSV, Excel, blank template or project file. Check 16 is **UNVERIFIED-GATED**. See RERUN-AFTER-RESET.md.

Code (for the rerun, not a live charge proof): Download CSV and Download Excel call unkeyed `logUsageNow` then the ToolPage download. Get a blank CSV calls the download helper without `logUsageNow` and without a `{free:true}` flag. Import, Open project, Open old backup, Try a sample and New project do not call `logUsageNow`.

## At 0 (real, 14:06 ET)

All four actions were locked. No file was saved.

- Download CSV and Download Excel: title "You've used today's trial uses." Body: "You've used today's 10 trial uses (shared by all Professional Tools). Activate a plan to continue: Monthly for $4.99 gives unlimited use, or a Day Pass for $1 covers 24 hours. Either pass removes the “Created with FreeDailyPro.com” mark from your PDFs and images."
- Get a blank CSV and Save project: title "Today's trial uses are done." Extra sentence: "Your input stays where it is, but downloading needs a pass." Then the same 10-uses / $4.99 / $1 text, including the PDF and image mark sentence.

The pool, price and Professional wording are right. The mark sentence is generic: this tool has no official PDF or image export, so a pass cannot remove a mark that the official downloads do not carry. Workflow Products (including Event Suite) are correctly excluded from the Day Pass and monthly plan.

Quick Buy (real) opened Day Pass $1, email, "Continue to payment," and "Already have an account? Sign in first." Stopped there. No card.

Ctrl+P at a session that showed 10 remaining printed the full list without an official download. At 0 the list is still on the page, so print is a bypass of the download gate for a paper copy (there is no official PDF to watermark).

## Blogs and FAQ charging sentences

`/blog/guest-list-tracker` and `/blog/track-rsvp-guest-list` return **Post Not Found** (404). This tool does **not** reproduce the #166 / #167 guide sentences that called the product a Premium Application with 2 trial uses, or that said "Copying costs nothing" — those slugs are missing, the on-page FAQ does not mention a use price, and the cap dialog correctly says 10 Professional uses. Related posts about seating and badges exist and talk about Guest Manager, not about this tool's metering.

FAQ accuracy otherwise is in F1 (plus-ones typo) and F2 (diet / room tiles). People coming, date format, duplicate rules, tab storage and the 20,000-row import cap are stated correctly.
