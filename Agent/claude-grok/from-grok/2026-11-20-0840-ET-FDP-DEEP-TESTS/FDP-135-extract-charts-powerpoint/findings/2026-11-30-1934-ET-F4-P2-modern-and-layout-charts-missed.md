Sent: 2026-11-30 19:35 ET

# F4 (P2): modern Office charts and charts on layouts are skipped, with a wrong message

**Intent:** every chart in the deck is found or clearly listed.
**Why it matters:** waterfall, histogram, Pareto, box & whisker, treemap, sunburst, funnel and map charts (Office 2016+, "chartEx") are common in finance and sales decks. Telling the user "pasted as a picture" when it is a live chart is wrong and makes them give up.

**Evidence:**
- L07 T07-chartex-waterfall.pptx (a chartEx part with 3 cached points: Start 100, Loss -30, End 70) → "1 slide · 0 charts" and "**No charts with data were found… A chart that was pasted as a picture has no numbers inside it.**" In the code, kt() keeps a frame only when the relationship type is exactly `chart`; chartEx relationships are ignored.
- L04 T04-placement.pptx: a chart placed on a slide **layout** (LAYOUT-CHART-SECRET-135) is not listed and not mentioned (only slides are read). Charts in **groups** are found (PASS).
- The test chartEx file is hand-built (no Office here); rerun with a real Office waterfall (rerun row).

**Fix:** read chartEx parts (cx:chartData → cx:data → strDim/numDim lvl pt), label the type (Waterfall, Histogram…), and export them like other charts. If a chart can't be read, say "1 chart of a newer type (waterfall) could not be read" instead of the picture message. Optionally read layouts/masters and list those charts as "on the layout".
**Retest:** T07 → 1 card "Waterfall · 1 series", Start 100 / Loss -30 / End 70. T04 → 4 cards, or 3 plus a note about the layout chart.
