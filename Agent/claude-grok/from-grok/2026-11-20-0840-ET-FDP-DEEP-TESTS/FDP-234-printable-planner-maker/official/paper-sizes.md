Sent: 2026-12-06 07:16 ET

# Paper sizes used by the planner PDF — checked 2026-12-06 (America/New_York)

The FAQ says US Letter and A4, landscape or portrait. `docKit` `PAPER` values are in typographic points (1/72 in), the PDF standard.

| Name | Expected | Typical pdf-lib / ISO |
|---|---|---|
| US Letter | 612 × 792 pt (8.5 × 11 in) | ANSI/ASME Y14.1 |
| A4 | 595.28 × 841.89 pt (210 × 297 mm) | ISO 216 |

Official downloaded PDFs were not measured (pool at 0). Source uses `PAPER[o.paper]` and swaps width/height for landscape.
