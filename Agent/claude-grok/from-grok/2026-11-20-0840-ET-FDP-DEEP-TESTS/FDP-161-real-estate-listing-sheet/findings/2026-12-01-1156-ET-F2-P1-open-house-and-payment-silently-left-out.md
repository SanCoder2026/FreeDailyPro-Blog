Sent: 2026-12-01 11:57 ET

# F2 · P1 · Open house box and payment estimate silently left out; text cut without notice · 2026-12-01 11:56 ET

**Verified:** sim-module, the site's own unchanged flyer builder (`live/sim/*.pdf`, renders in `analysis/render/`). The real download is gated today (rerun row R6 confirms on a real file).

**What happens:** the builder lays out the page from the top. When it runs out of room above the agent band, it stops drawing, with no warning and no second page (`if (U - m < R + 6) break`, `if (B < R + 20) break`).

| case | what the user entered | what the PDF has |
|---|---|---|
| **us-default** (5 photos, 8 features, 3-line description, open house "Sat Dec 5, 1–3 pm", payment ticked) | open house and payment | **neither the open house box nor the payment estimate**; the toast says "Flyer downloaded" |
| a4 (same inputs) | same | open house shown, **payment left out** |
| one photo (same inputs) | same | both shown |
| long-text | 16 features, long description, open house, payment | 8 of 16 features (the box says "up to 14"), description cut mid-text, **no open house, no payment** |
| two-line address | "4521 North Zelda Harbor Boulevard Unit 12" | the city/state/ZIP line is drawn below the banner, under the main photo: **"Springfield, IL 62704" disappears** |
| long address | 3 lines' worth | only the first 2 lines; "Building C Zelda Harbor" dropped |
| long contact line | phone, email, website | cut at 110 characters ("https://www.harbo") |

**Why P1:** an open house flyer that leaves out the open house time, printed and handed out, defeats the purpose. The user is told "Flyer downloaded" and the page's own tip says "put the open house time where it is easy to see". Here, the default input with 5 photos already triggers it.

**Fix (Intent / Outcome):**
- reserve space for the open house box first (put it under the banner or beside the price);
- if anything does not fit, say so before download ("Open house box does not fit: remove a photo row or shorten the description") or shrink the photo strip;
- wrap the city line below a 2-line address inside the banner;
- show "x of y features fit".
