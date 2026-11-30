Sent: 2026-11-30 10:14 ET

# F1 (P1, live) Misses PowerPoint "Error" items and reports "No problems found" on a deck PowerPoint would flag

Generated 2026-11-30 10:14 ET.

Ground truth is in testfiles/ground-truth.json, built by scripts/make120.py. Scoring is analysis/score.md, from the in-page CSV with the same rows as the on-screen report.

| deck | ground-truth items | reported | precision | recall | PowerPoint-rule recall |
|---|---|---|---|---|---|
| GT01 (one issue per slide, 22 slides) | 23 | 18 | **1.00** (0 false positives) | 0.78 | 14/17 = 0.82 |
| GT02 (clean deck) | 0 | 0 | no false alarms | — | — |
| GT03 (only hard cases) | 5 | 0 | — | 0.00 | 0/2 |

Missed, and PowerPoint has a rule for each:
- **Shape without text and without alt text** (GT01 slide 21 arrow; GT03 slide 5). PowerPoint lists this under "Missing alternative text" (Error). The code only checks `pic` and chart/diagram/OLE frames. The FAQ says it checks "pictures, charts and diagrams", and "What can be fixed" mentions "objects", but no page lists plain shapes as unchecked.
- **Video without alt text** (GT01 slide 16). Media are skipped for alt; only the generic "captions cannot be checked" note is shown.
- **Text on the slide background with low contrast** (GT01 slide 10 second box, 1.6:1; GT03 slide 3). This one **is disclosed** ("not judged … use PowerPoint's own checker").

Also missed, with no PowerPoint rule: colour-only meaning (not listed as unchecked), text inside a picture with weak alt (disclosed), and 9 pt text inherited from a list style. The 12 pt rule only reads sizes set on the run, which isn't disclosed.

**GT03 headline:** "No problems found in what this tool can check." The qualifier and the FAQ answer "Does a clean report mean my deck is accessible? No." are honest. But the main line is a green-looking all-clear on a deck that PowerPoint flags with 1 Error and 1 Warning. Because a PowerPoint Error rule (shape alt text) is missed and not listed as a limitation, this is rated **P1**.

**Fix:**
- Check `sp` shapes that have no text and no `descr` (skip placeholders, connectors and decorative), and check video/audio alt text.
- Read inherited font sizes from lstStyle, the layout and the master.
- Add "colour alone" and "non-text shapes" to the list of things it can't check until they are covered.
- When the result is clean, word it as a scope statement, for example "No problems found in the 15 checks this tool runs — see what it cannot check".

**Caveat:** the PowerPoint column uses Microsoft's published Accessibility Checker rule list, because PowerPoint isn't on the box. Running the real checker on GT01 is a rerun row.
