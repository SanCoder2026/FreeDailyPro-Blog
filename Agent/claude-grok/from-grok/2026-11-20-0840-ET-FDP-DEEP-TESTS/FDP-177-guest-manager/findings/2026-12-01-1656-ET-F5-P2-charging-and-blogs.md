Sent: 2026-12-01 16:57 ET

# F5 — P2: charging (partly verified) and the guides

## Live charging (guest, America/New_York)

- Sample uncharged (context C, 16:42 ET, 2→2).
- Make badges PDF 2→1, one `usage.log` (`toolId: guest-manager`), file received. **No double count** even though the code calls `logUsageNow` and then the ToolPage download helper.
- Download CSV 1→0, one `usage.log`, file received.
- Dietary Copy text at 0 remained 0 (unknown guest).
- Save project at 0: cap “Today's trial uses are done”, 2 Premium trial uses, **$9.99 / $3**, mark-removal sentence, no file.
- At 0, also locked with the same Premium prices and no file: Get a blank CSV, Download Excel, badges Test page, labels Test page.
- Door check (upload a signed QR, Check in Maya) stayed at 0 remaining — not an export.
- Quick Buy: Day Pass $3 email prompt; stopped; no card.

UNVERIFIED-GATED (rerun): Excel, labels PDF, dietary PDF/CSV, blank CSV when uses remain, Test pages when uses remain, re-download, Save when uses remain, known-user Copy, Download txt / Share of a scanned code.

## Blogs and FAQ

Linked official guides that return 200:

- `/blog/print-name-badges-with-qr-door-passes` — correctly describes Guest Manager, signed passes, saving the project for the door device, and “each export counts one usage; browsing/editing does not.” It frames three steps (list, badges, door) and undersells Needs and Labels slightly.
- `/blog/assign-guests-to-tables-seating-chart` — seating guide; links Guest Manager correctly.

404: `/blog/guest-manager`, `/blog/event-guest-manager`, `/blog/guest-list-tracker`, `/blog/track-rsvp-guest-list`, `/blog/name-badge-maker`, `/blog/dietary-access-summary`, `/blog/qr-door-pass`, `/blog/print-guest-labels`, `/blog/manage-event-guests`, `/blog/check-in-guests-offline`.

FAQ is accurate on shared steps, sample, tab storage, and “each export counts one usage.” It does not mention that Save, blank CSV and Test page are metered/gated, or that Diet notes include invited guests.

Suggested direction: document Save, the template and Test page as exports. Fix or drop 404 “keep reading” style slugs. Do not use the word “free” in new copy.
