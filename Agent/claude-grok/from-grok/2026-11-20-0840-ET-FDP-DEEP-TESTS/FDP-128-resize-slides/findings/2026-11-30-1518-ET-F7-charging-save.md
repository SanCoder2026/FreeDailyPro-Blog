Sent: 2026-11-30 15:19 ET

# F7: charging, saving and payment at 0 uses

Generated 2026-11-30 15:18 ET.

**Pool**
- "Trial: 10 uses/day · 0 remaining today" all session. fdp-usage-v1 showed 10/10 at the start and end of every run.
- Live charging could not be tested; that is a rerun row.

**What is free**
- Dropping a deck, every size, mode and text change (rebuilt after 450 ms) and the Before/After previews (up to 12 thumbnails) all work at 0 uses.
- The resized .pptx exists in the page (the *sim* blobs).
- .ppt and .odp are converted on the server at 0 uses (Q3).

**Gated**
- **"Download the resized file":** the cap dialog ("Today's trial uses are done… Monthly $4.99 / Day Pass $1").
- **Inline link:** "Get a Day Pass to download".
- **Save to Google Drive:** the same cap dialog; no popup.
- **Save to my cloud storage:** "$4.99 per month, 1 GB… Sign in with your email first". I did not sign in.
- **Open from Google Drive:** present; not used (it needs sign-in).
- **Quick Buy:**
  - Day → email form; I stopped there.
  - Monthly → Stripe checkout (URL redacted); I stopped there.
  - No card was entered.
- **Share this tool:** "Link copied to clipboard", with the canonical URL only.

**Reload:** a reload drops the deck back to "Drop a PowerPoint file". Nothing is stored.

**Privacy text:** "A request that counts the use goes to this site when you download and carries no part of your file." This could not be verified at 0 uses (rerun row).
