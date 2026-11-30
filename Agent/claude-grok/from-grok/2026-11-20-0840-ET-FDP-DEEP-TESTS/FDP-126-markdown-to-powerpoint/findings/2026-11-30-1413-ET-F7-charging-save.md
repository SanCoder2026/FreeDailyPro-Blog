Sent: 2026-11-30 14:13 ET

# F7: charging, saving and payment at 0 uses

Generated 2026-11-30 14:13 ET.

**Pool**
- "Trial: 10 uses/day · 0 remaining today" all session. fdp-usage-v1 showed usageToday 10/10 at the start and end of every run.
- Live charging could not be tested; that is a rerun row.

**What is free**
- Typing, the live preview, the thumbnail strip, looks and brand all work at 0 uses.
- The deck is built in the page on every pause in typing (700 ms debounce). The *sim* blobs are the bytes Download would hand over.
- No use request is sent while typing or building. The only requests are analytics hits (funnel.hit and insight.hit, at most 449 bytes, no text).
- The page's privacy text says the use is counted at Download. That is not testable at 0; it is a rerun row.

**Gated**
- **Download:** the cap dialog "Today's trial uses are done. Your input stays where it is, but downloading needs a pass … Monthly $4.99 / Day Pass $1". The text is kept while the dialog is open, but it is lost on reload (F5).
- **Inline link:** "Get a Day Pass to download" (16 px tall on iPhone).
- **Save to Google Drive:** the same cap dialog; no popup.
- **Save to my cloud storage:** "$4.99 per month, 1 GB … Sign in with your email first". Not signed in.
- **Quick Buy:**
  - Day → email form ("Enter your email and go straight to payment"); I stopped there.
  - Monthly → Stripe checkout (URL redacted); I stopped there.
- **Share this tool:** "Link copied to clipboard", with the canonical URL only.

**Wording (P3)**
The cap dialog says a pass removes the "Created with FreeDailyPro.com" mark from "PDFs and images". That is irrelevant for a .pptx (same as #124/#125).
