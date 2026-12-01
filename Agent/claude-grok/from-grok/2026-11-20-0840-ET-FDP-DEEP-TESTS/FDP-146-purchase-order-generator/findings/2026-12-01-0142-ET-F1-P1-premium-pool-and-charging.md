Sent: 2026-12-01 01:43 ET

# F1 · P1 · Premium pool and charging (cross-tool) — 2026-12-01 01:42 ET

**What happened:**
- Side probe, 01:27 ET, fresh profile, strip "2 remaining today":
  - Load profile (crafted file) → Save profile: a file `Crafted-Buyer-Co-i.fdp-profile.json` downloaded, then `usage.log`, and the next check was `usage.check true/1`.
  - Try a sample → Save project: `Sample-offsite.fdp-project.json` downloaded, then `usage.log`, and the next check was `false/2`.
  - **The day's two Premium trial uses were gone without a single purchase order.**
- Zero probe, 01:39 ET, "0 remaining": Save profile and Save project both open the cap dialog "Today's trial uses are done — Your input stays where it is, but downloading needs a pass". Open project and Load profile still work.
- The form is cleared on reload (F3), so at 0 uses a trial user can neither download nor keep their work.
- Flicker: fresh profiles were allowed at 01:17 and 01:27 and refused at 01:19, 01:21–01:37 (B-sim), 01:29 and 01:39.
- The cap dialog (Generate) says: "Either pass also unlocks every Professional Tool and removes the “Created with FreeDailyPro.com” mark from your PDFs and images." (cross-tool sentence). Generate shows "You've used today's trial uses"; the saves show "Today's trial uses are done": two headings for the same state.
- This answers the #145 rerun row "Save profile at >0 Premium uses: is it charged?": yes, on this shared profile bar.

**Why it matters:** the user's own settings file costs the same as the paid output, and once the pool is empty they lose their work on reload.

**Fix (no ad or layout change):**
- Don't log a use for Save profile / Save project, and allow them at 0 uses.
- If saves must count, say so on the buttons ("uses 1 trial use").
- Settle the pool flicker.
- One dialog heading; mark sentence per the cross-tool decision.

Evidence: evidence/results/side/side.json (saveProfile, proj-Save project, usageAll), side/zero.json, A-real/C-real log.json, dialog-*.jpg.
