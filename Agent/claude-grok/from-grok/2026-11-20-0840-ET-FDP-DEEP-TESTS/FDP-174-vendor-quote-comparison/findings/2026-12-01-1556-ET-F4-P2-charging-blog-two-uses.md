Sent: 2026-12-01 15:57 ET

# F4 — Charging, CSV template, and the official guide's "2 trial usages" (P2)

## Charging (real, two guest profiles)

Official capture (unknown guest, strip started at 10):

| Action | Strip |
|---|---|
| Try a sample, Open project, score toggle | unchanged |
| **CSV template** (headers only) | **10→9** |
| Download CSV | **9→8** |
| Re-download CSV | **8→8** (file still downloaded) |
| Copy (toast Copied, clipboard filled) | **8→8** |

DOM (fresh profile, `fdp-usage-v1` already present before Copy):

| Action | Strip |
|---|---|
| Typo adds, Open, Accept, Add to budget (and the duplicate-line error) | unchanged |
| Copy | **10→9** (usageToday 0→1) |
| Download CSV and re-download | **9→9** (see R2; official first CSV is the cleaner measurement) |
| Save project (accepted quotes + budget line, 2,987 bytes) | **9→8** |

`useShareGate` sets `counted: known && !paid`, so Copy is uncharged for an unknown guest and charged once the usage record exists (same as #173). Save on this page uses the shared ToolPage download helper and **is metered**, like #171/#172 and unlike #173's direct blob. CSV template calls that helper without `{ free: true }`, which is why an empty header file costs a use. Re-download of the comparison CSV did not drop the strip (#162 not reproduced here).

Cap dialog and Save/template at 0 uses were not reached (R1, R3, R4).

## Blog and FAQ

Official guide `/blog/vendor-quote-comparison` is 200, dated 25 October 2026, and correctly describes grouping, expiry, weighted score, Accept and Add to budget. The Steps section says: **"Copy the comparison as text, or download it as a CSV. The download counts as one of your 2 trial usages for the day."** This page is a Professional Tool with **10** trial uses a day. That is the #166–#172 Premium / 2 uses slip, reproduced here.

Unlinked slugs 404: `/blog/compare-vendor-quotes`, `/blog/vendor-quotes`, `/blog/vendor-quote-manager`, `/blog/event-vendor-quotes`, `/blog/compare-quotes-side-by-side`.

FAQ grouping, mixed currency, accept → reject, tab storage and "no currency conversion" match the live code. "When not to use it: It compares price only" should mention the optional weighted score.
