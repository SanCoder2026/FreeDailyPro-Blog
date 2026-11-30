Sent: 2026-11-30 16:56 ET

# F9 (P2/P3): phones and accessibility

Generated 2026-11-30 16:56 ET.

- **iPhone SE (matrix, real WebKit):** scrollWidth 329 / 320 before a file is loaded (a header button). After D01 loads (px131-side.js) the page is 329 px wide. iPhone 13 stays 390 px (the thumbnail strip scrolls inside itself; better than #130).
- **Targets:** option and look buttons 32 px high; "Get a Day Pass to download" link 16 px high; the Max lines box 36 px.
- **ja desktop:** 1369 / 1366 horizontal overflow.
- **axe, desktop (matrix):** aria-hidden-focus (serious, `aside`), color-contrast (serious, `.text-muted-foreground/50`), label-content-name-mismatch (serious, `.right-2`), region (moderate). Pixel 7: color-contrast.
- **axe, loaded tool:** aria-allowed-role (minor, 9: thumbnail buttons with role="listitem"). Thumbnail alts: "Slide 1 of 9" then empty.
- **Keyboard:** 27 tabs from the top to the drop zone.
- **Ads:** placement only. On phones the ad block follows "Open from Google Drive" directly; keep it in a reserved fixed-height slot so the outline and preview do not jump while it loads.
- Retest: test-cases T9.
