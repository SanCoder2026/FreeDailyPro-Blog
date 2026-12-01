Sent: 2026-12-01 12:31 ET

# F6 · P3 · Page: blog accuracy, video, mobile, locales, SEO, a11y · 2026-12-01 12:30 ET

- **Blog:** two linked posts ("Build a Printable Event Programme PDF", "Build a Run-of-Show Cue Sheet and Stage Timer"); /blog/agenda-builder is 404.
  - The programme post's worked example tells users to type lines like `09:00-09:45 | Opening keynote | Maya Chen | Ballroom A` (and step 3: "time | title | presenter | room").
  - The site's parser **skips that line** ("does not start with a time"), because the title must follow the time with a space, not "|" (`live/blogline.json`). Check 9 is PARTIAL.
- **Video:** none, only the channel link (check 10 FAIL).
- **Mobile:** 329 px at 320 and 377 px at 360 (the header button, same as #155–#161).
- **Locales:** /ar returns 404; the other locale pages are English.
- **SEO:** title "Agenda Builder - Printable Event Programme PDF", description, H1 "Agenda Builder", canonical, hreflang, FAQ JSON-LD (all 5 Q&A), BreadcrumbList are present; og:image is the default; no "meeting agenda" or "event programme maker" wording in the H1.
- **a11y and devices:** axe: label-content-name-mismatch (serious, 1: the header button) and region (moderate, 1) on desktop; colour-contrast (2, the muted ad labels, placement fix only) on Pixel 7. Devices: iPhone SE 329 px at 320 (header button); iPhone 14 Pro Max, Pixel 7, Galaxy S9+, iPads, desktop Chrome/Firefox/WebKit all fit; ja desktop 1,369 px at 1,366. The Day box defaults to the device's local date (Tokyo 2026-12-02, New York 2026-12-01); prices stay $1 / $4.99 in de/fr/hi/ar/ja contexts; the de-DE context shows the cookie banner.
