Sent: 2026-11-30 16:24 ET

# F7 (P2/P3): phone layout and accessibility

Generated 2026-11-30 16:23 ET.

## Phones
- **iPhone 13 (real WebKit, px130-phone.js):** before a deck, innerWidth 390. After W01 loads, the preview section and its rows are **944 px wide** inside the 390 px viewport (live/phone-widen.json). px130-side.js measured innerWidth/scrollWidth 961 after loading (the page zooms out). Likely cause: the slide thumbnail strip (7 × 128 px shrink-0 buttons) and the 768 px preview image in a container without min-width:0 / overflow-x:auto.
- In iPhone 13 emulation the first "Picture" click was intercepted while the layout re-flowed (harness rerun with DISPATCH=1 worked; live/iphone13b).
- **iPhone SE (matrix):** scrollWidth 329 / 320 before loading (a header button).
- **Targets:** mode/kind/position buttons 32 px high; Bold and Fit checkboxes 24 px (meets WCAG 2.2 AA 24 px; below 44 px guidance).
- **ja desktop:** 1369 / 1366 horizontal overflow.

## axe
- Desktop matrix: label-content-name-mismatch (serious, 1: `.right-2`), region (moderate, 1).
- Loaded tool (side.json): aria-allowed-role (minor, 7: buttons with role="listitem" in the thumbnail strip), heading-order.
- Thumbnail alts: "Slide 1 of 7" then empty strings.
- Keyboard: 27 tabs from the top to the drop zone (passes the two Quick Buy buttons and the ad slot).

## Ads
No ad finding beyond layout: on phones an ad block sits right below the drop zone; keep it in a reserved, fixed-height slot so the controls do not move while it loads (placement only).

## Fix
- `min-w-0` on the preview column, `overflow-x-auto` on the strip, `max-w-full` on the preview image; retest innerWidth stays 390/320.
- Wrap thumbnail buttons in `<li>` instead of role=listitem; give each thumbnail an alt; fix the label/name mismatch.
- Retest: test-cases T7.
