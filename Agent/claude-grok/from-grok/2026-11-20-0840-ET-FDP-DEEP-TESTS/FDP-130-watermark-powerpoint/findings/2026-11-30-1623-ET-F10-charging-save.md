Sent: 2026-11-30 16:24 ET

# F10 (info): charging, save and payment at 0 trial uses

Generated 2026-11-30 16:23 ET. The pool was 10/10 used (fdp-usage-v1 allowed:false) all session, so no live charging could be measured. Rerun rows are in RERUN-AFTER-RESET.md.

- **Build is free; download is gated.** Dropping and changing settings rebuilds the file (450 ms debounce) with no use request; the strip stays "0 remaining today".
- **Download.** "Download the new file" opens the cap dialog: "Today's trial uses are done … downloading needs a pass. You've used today's 10 trial uses (shared by all Professional Tools)". No file is handed over.
- **Cap dialog wording.** It says "Either pass removes the 'Created with FreeDailyPro.com' mark from your PDFs and images." This tool adds no mark (no FreeDailyPro string in any output). For PowerPoint tools say "Either pass gives unlimited downloads" or "removes ads", or keep the sentence only on tools that add the mark (same as #129 F10).
- **Save to Google Drive** → the same cap dialog. **Save to my cloud storage** → "Add cloud storage, $4.99 per month, 1 GB … Sign in with your email first". Not continued (no sign-in).
- **Quick Buy:** Day ($1) → email prompt, stopped. Monthly ($4.99) → Stripe checkout (URL redacted), stopped, no card.
- **Share:** "Link copied to clipboard", tool URL only.
- **Server conversion at 0 uses:** .ppt/.odp/.potx/.pptm are uploaded and converted before any use is counted (F6, Q6).
- Phone emulation runs did not always capture the dialog text after Download (harness; rerun row).
