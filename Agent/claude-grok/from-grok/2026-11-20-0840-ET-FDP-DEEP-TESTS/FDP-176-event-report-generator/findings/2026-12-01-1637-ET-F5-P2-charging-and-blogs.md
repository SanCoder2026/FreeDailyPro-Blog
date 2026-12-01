Sent: 2026-12-01 16:38 ET

# F5 — Charging (partly verified) and blogs

## Official charging

Session A, 16:17 ET, opened at **2 remaining**:

| Action | Strip |
|---|---|
| Open + Try a sample + walk all four steps | 2 (uncharged) |
| Closure report PDF | 2→1 |
| Certificates, one PDF of five | 1→0 |
| Copy text (clipboard succeeded, unknown guest) | 0→0 |
| Save project | 0→0, no file, cap dialog $3 / $9.99 |

Session B, 16:20 ET, a fresh context opened at **2 remaining** again:

| Action | Strip |
|---|---|
| Profit statement PDF | 2→1 |
| Dietary and access PDF | 1→0 |

Quick Buy (at 0): “Premium Day Pass, $3”, email field, “Continue to payment” / “Sign in first.” Stopped. No card field.

Code: each Download PDF/CSV/Excel and “Download certificates” (PDF or ZIP) calls `logUsageNow` or `checkExport` once. Copy uses `gateShare` (`counted: known && !paid`). Save uses the ToolPage helper without `{ free: true }` and was locked at 0. Certificate and dietary previews do not call the gate.

Still UNVERIFIED: ZIP vs one PDF (code says one use for the ZIP), re-download, profit/dietary/guest CSV/Excel, known-user Copy, sign-in mark exemption, Save when uses remain.

The Professional pool stayed separate (siblings showed 10 remaining while this page was at 0).

## Blogs and FAQ

200: `/blog/close-event-with-report-and-certificates` — the right topic. It correctly names the four steps, says the sample has no attended guests (so the report says attendance has not been marked), calls this a Premium Application with **2 trial uses a day**, and says each export counts one usage and **copying text does not**. Live Copy was unmetered for an unknown guest at 0 remaining. Known-user Copy is UNVERIFIED.

The gala walk-through is a worked example, not a claim about the live sample. Linked “write an event closure report PDF” and “make attendance certificates for event guests” 404 at `/blog/write-an-event-closure-report-pdf` and the other slugs tried in the side script.

404: `/blog/event-report-generator`, `/blog/event-closure-report`, `/blog/event-closure-report-maker`, `/blog/attendee-certificates`, `/blog/event-profit-statement`, `/blog/close-out-your-event`.

FAQ on this page is accurate on uses, sample and tab storage. It does not say Save is an export, that notes are not in the project, or that certificate dates default to today.

Suggested direction: publish or drop the 404 slugs. Mention Save and the certificate date default. Do not use the word “free” in new copy.
