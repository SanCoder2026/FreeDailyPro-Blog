Sent: 2026-12-01 13:26 ET

# F5 · P3 · Page, blog, mobile, locales, video · 2026-12-01 13:25 ET

**Blog (*Write an Event Closure Report PDF*, 28 Oct 2026):**
- The worked 140-guest gala is **exact** (112/121 = 93%, 135 heads, $31,600 / $24,350 / $7,250, 22.9%, per head $180.37 / $234.07).
- The six sections, the rate formula, “if nobody is marked Attended, it says so”, other currencies, and the first-ten open tasks are all accurate.
- **Wrong or incomplete:** “Copy text is not metered” (F2); “Save the project so the report can be rebuilt” does not mention that venue, organiser and the four note boxes are not in the project (F1); “the report carries counts only” — the vendors section lists vendor names and amounts, and tasks list owners; notes can include names.

**FAQ / guide:** attendance and finance sources and privacy are accurate. It does not say that Copy is metered, that notes are not saved, or that costs may include line tax. It correctly says the tool does not collect surveys.

**Video:** no tool walkthrough is embedded (no VideoObject JSON-LD). Only the site channel link `https://www.youtube.com/@freedailypro`.

**SEO / locales:**
- Title, description, H1, canonical, FAQPage / SoftwareApplication / Breadcrumb JSON-LD: present. Default `og:image` (`og-default.png`). After load, hreflang lists en, es, pt, fr, de, ja, hi, zh, ko, id and x-default — **not ar**. `/ar/tool/event-closure-report-maker` is 404. Other locale URLs are 200, but the H1 and the form stay in English; chrome (breadcrumb, trial strip) is translated. Prices stay $1 / $4.99.

**Mobile:** 329 px at 320 and 377 px at 360 (header button), same placement as #162–#164. 390 px fits.

axe: label-content-name-mismatch (serious, 1: the header button) and region (moderate, 1) on desktop. Pixel 7 also reported document-title, html-has-lang, landmark-one-main and page-has-heading-one; the live page has a title, lang, main and H1, so those look like a flaky or ad-frame pass (placement fix only if they are the ad). Devices: iPhone SE and Galaxy S9+ 329 px (header button); iPhone 14 Pro Max, Pixel 7, iPads, desktop Chrome/Firefox/WebKit all fit; ja desktop 1,369 px at 1,366. de-DE and fr-FR contexts show the cookie banner; prices stay $1 / $4.99.

**Quick Buy:** Day Pass, $1, “Enter your email and go straight to payment…” (stopped; nothing typed).

Evidence: `live/side/side.json`, `blog/*.txt`, `live/dom/m360.png`.
