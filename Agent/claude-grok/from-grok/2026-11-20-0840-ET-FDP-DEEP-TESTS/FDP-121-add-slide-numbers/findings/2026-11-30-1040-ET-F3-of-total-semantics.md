Sent: 2026-11-30 10:40 ET

# F3 (P2 / question): "3 / 12" shows the last number, not the slide count, and goes stale

Generated 2026-11-30 10:40 ET · evidence: results/main A3, A4; analysis/render.json A4-deleted2.

- **Start 5 on an 8-slide deck** gives "5 / 12" … "12 / 12". The total is the last number, not the 8 slides.
- **Start 0 with the title slide bare** is right: 7 numbered slides show "1 / 7" … "7 / 7".
- **Hidden slides count toward the total.** N01 has one hidden slide and shows "/ 8", so the audience sees 7 slides ending at "8 / 8", with a jump from 4 to 6.
- **After deleting two slides** from a numbered 5-slide deck, LibreOffice shows "1/5, 2/5, 3/5". This is disclosed: "will not update".

## Outcome wanted
1. Say what the total means in the hint next to the style ("total = last number").
2. Consider an option to skip hidden slides in the total, with Santosh's decision (Q3).
3. The status line already says "(5 to 12)". Add "total shown: 12".
