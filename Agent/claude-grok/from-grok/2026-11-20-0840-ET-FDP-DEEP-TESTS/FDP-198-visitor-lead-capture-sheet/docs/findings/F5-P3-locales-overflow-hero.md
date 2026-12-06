Sent: 2026-12-05 23:29 ET

# F5 — P3 Locales, overflow, hero strip, YouTube

**Severity:** P3

- Hero trial line is correct (10 uses/day, remaining count, $1 and $4.99). The pass chips say **“Ads-free unlimited usage”** and there is **no “Professional Tool” tier chip** (same as #190–#196; #193 had both right). JSON-LD `SoftwareApplication` `Offer` is `$4.99` / `MON` only (no $1 day-pass offer).
- Overflow of the sticky header: **9 px at 320**, **17 px at 360**, **0 px at 390**. Offenders are `header.sticky` / `.container`. This tool is likely used on a phone at a booth, so the same header overflow is more visible than on a desktop planner.
- Locale pages: `/es`, `/fr`, `/de`, `/pt`, `/ja`, `/zh` return 200 with `lang` set, but the title and H1 stay English (“Visitor Lead Capture Sheet”). `/ar/tool/visitor-lead-capture-sheet` is **404** (“Hmm, we couldn't find that page”). Probe counted 11 hreflang links.
- The only YouTube link is the channel `https://www.youtube.com/@freedailypro`, not a tool video.
