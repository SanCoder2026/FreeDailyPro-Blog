Sent: 2026-12-01 16:38 ET

# F6 — P3: locales, overflow and video

- `/ar/tool/event-report-generator` is **404**.
- `/es`, `/pt`, `/fr`, `/de`, `/ja`, `/hi`, `/zh`, `/ko`, `/id` return 200 with translated chrome, but the H1 and title stay English: “Event Report Generator - Closure Report and Certificates.”
- Overflow: 320 CSS px scrollWidth **329**. 360 px scrollWidth **377**. Ads sit in reserved slots — placement only.
- YouTube: only `https://www.youtube.com/@freedailypro`. No tool-page walkthrough (check 10 FAIL; check 12 N/A).
- Axe: label-content-name-mismatch and region on chrome; color-contrast samples were ad-container muted text — do not recommend removing ads.

Suggested direction: translate H1; do not 404 `/ar` if Arabic is in scope. Tighten the 320/360 overflow. A short walkthrough would close the YouTube check.
