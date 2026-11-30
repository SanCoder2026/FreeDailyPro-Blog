Sent: 2026-11-30 16:56 ET

# F4 (P2, known #124 F5, unchanged): the .pptx is written uncompressed

Generated 2026-11-30 16:56 ET.

| case | deck | as built (STORED) | same parts, deflated |
|---|---|---|---|
| A01 | D01, 9 slides | 150,485 B (all 56 parts stored) | 39,016 B (3.9× smaller) |
| B04 | D04 long report (200 sections, 1,600 paragraphs, 4 × 120-row tables) → **669 slides** | 8,693,447 B (2,696 parts stored) | 1,767,741 B (4.9× smaller) |

- The size line says "669 slides · 8.29 MB". There is no warning or cap at 669 slides.
- markdownDeck still calls `write({ outputType: "uint8array" })` without `compression: true` (now/js/markdownDeck…pretty.js line 639).

Fix: `compression: true`. Consider a note above ~150 slides ("This makes 669 slides; try Heading 2 or shorten the outline"). Retest: test-cases T4.
