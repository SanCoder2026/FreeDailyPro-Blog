Sent: 2026-11-30 10:40 ET

# F9 (P2): content, platform, accessibility and duplication

Generated 2026-11-30 10:40 ET · evidence: blog/*, video/channel-*.txt, matrix/*, a11y.json.

**Content.**
- /blog/add-slide-numbers and /blog/how-to-add-slide-numbers-in-powerpoint both show "Post Not Found".
- There is no YouTube video: 524 videos and 468 Shorts were checked, and none is about slide numbers.

**Layout.** iPhone SE overflows by 9 px (329 > 320); this is a reserved-width fix for the in-page slot. Galaxy S9+, iPads and desktops are fine.

**Accessibility (axe).** These are the issues found:
- The thumbnail buttons use `role="listitem"` (aria-allowed-role, 6 instances).
- The "Before" heading is an h3 with no h2 above it (heading-order).
- label-content-name-mismatch on one icon button.
- Colour contrast of the ad caption text (placement styling only).

Tap targets that are too small:
- the "Leave the first slide…" checkbox is 24×24;
- the "Get a Day Pass to download" link is 16 px tall.

**Duplication (checked live).**
- No PowerPoint header/footer tool exists: powerpoint-header-footer, header-footer-powerpoint, add-header-footer, add-footer-powerpoint and slide-numbers are all "Tool Not Found". That leaves room to grow this tool into "Slide numbers, date and footer", which is PowerPoint's own Header & Footer dialog. No Word page-number tool exists either (add-page-numbers-word is Tool Not Found).
- Presentation Finisher (presentation-studio) lists "numbers" as one of its one-pass steps. Keep both: this page targets the search, and Finisher is the workflow. Make sure they share one numbering engine; whether they already do was not checked.
- Add Page Numbers to PDF is the PDF sibling. Cross-link them.
- Presentation Converter complements this tool (legacy input) and doesn't duplicate it.
