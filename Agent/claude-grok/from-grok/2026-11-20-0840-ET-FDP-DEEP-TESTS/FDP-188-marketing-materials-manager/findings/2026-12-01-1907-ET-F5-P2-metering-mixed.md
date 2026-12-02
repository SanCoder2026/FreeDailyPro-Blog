Sent: 2026-12-01 19:07 ET

# F5 P2 — Copy, Save and rapid successive exports do not agree

Live on this pack, one guest session, UTC day `2026-12-2`:

- Copy HTML at 2 remaining: toast “HTML copied”, clipboard 4,885 bytes, remain 2→1, `usageToday` 0→1. Copy was metered.
- Save project about one second later: official `Sample-offsite.fdp-project.json` (9,909 bytes) downloaded, remain stayed 1, `usageToday` stayed 1. Save was not charged.
- Download as PDF (Letter) a few seconds later: remain 1→0, download occurred (last use).
- Copy HTML at already-0: body still matched “HTML copied” and the clipboard still held 4,885 bytes. The cap banner was not visible on the screenshot. The clipboard may have been stale from the first Copy; this is not a clean proof of a bypass.
- Save project at already-0: no file, capped.

Three export actions produced two decrements. That matches the #185 rapid-export skip more closely than a consistent “Save is never metered” rule (#187 Save did charge 1→0). Owner policy: copy and save each spend a use.

The official Invitation Automator blog said “copying is not metered”; this pack’s official blog does not mention Copy metering.
