Sent: 2026-11-30 14:47 ET

# F5: charging, saving and payment at 0 uses

Generated 2026-11-30 14:47 ET.

**Pool**
- The strip showed "Trial: 10 uses/day · 0 remaining today" all session.
- usage.check returned usageToday 10/10 at the start and end of every run.
- Live charging could not be tested. It is a rerun row.

**What is free at 0 uses**
- "Preview and download" builds the full deck and shows every slide as a picture:
  - a 960×540 main image;
  - 240×135 thumbnails.
- No use request is sent while previewing.
- At 960 px the preview is readable enough to copy the structure and wording without downloading (Q1). The original slides are 13.33 × 7.5 in, so this is not full print size.
- The .pptx and .potx Blobs exist in the page before Download (*sim*).

**Gated**
- **.pptx and .potx buttons:** the cap dialog "Today's trial uses are done… downloading needs a pass… Monthly $4.99 / Day Pass $1". It mentions "PDFs and images" (F3).
- **Inline link:** "Get a Day Pass to download", twice (16 px tall on phones).
- **Save to Google Drive:** the same cap dialog; no popup.
- **Save to my cloud storage:** "$4.99 per month, 1 GB… Sign in with your email first". I did not sign in.
- **Quick Buy:**
  - Day → email form; I stopped there.
  - Monthly → Stripe checkout (URL redacted); I stopped there.
  - No card was entered.
- **Share this tool:** "Link copied to clipboard", with the canonical URL only.

**Pricing note**
JSON-LD offers $4.99 per month. The Deck Maker it links to is $3 a day or $9.99 a month. That is a different tier, and it is not mentioned on this page (Q2).
