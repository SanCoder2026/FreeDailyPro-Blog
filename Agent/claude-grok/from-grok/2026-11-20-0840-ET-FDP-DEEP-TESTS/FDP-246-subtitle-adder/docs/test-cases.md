Sent: 2026-12-06 10:25 ET

# Test cases — #246 Video Subtitle Adder

| ID | Case | Result |
|---|---|---|
| T1 | Live load, Premium 2/day, $3, $9.99, not Workflow, not GATED | PASS |
| T2 | Default burn-in, H.264+AAC, 320×240, ~2 s, timed cues | PASS (Firefox identical bytes) |
| T3 | Style Large/Top/Yellow/dark box | PASS |
| T4 | Timing: cue only in the first half | PASS |
| T5 | Soft track (`mov_text`, cues preserved, stream copy) | PASS |
| T6 | VTT and ASS/SSA import | PASS (styling dropped, text kept) |
| T7 | BOM and CRLF | PASS |
| T8 | Bad timestamp / end-before-start / fake SRT | PASS (line-numbered errors) |
| T9 | Overlaps | PASS (allowed, no error) |
| T10 | Empty / whitespace SRT | PARTIAL (no inline alert until Add) |
| T11 | Devanagari shaping / Arabic RTL | PASS |
| T12 | CJK burn-in | PARTIAL (blocked, wrong toast) |
| T13 | CJK soft track | PARTIAL (succeeds; FAQ says rejected) |
| T14 | XSS in SRT | PASS (tags stripped, “alert(1)” painted, no dialog) |
| T15 | fake.mp4 | PARTIAL (fails quickly, no hang, no log; wrong toast) |
| T16 | not-a-video.txt | PASS |
| T17 | Typo set | N/A (selects only) |
| T18 | Reset | PARTIAL (file cleared; SRT/style/soft sticky) |
| T19 | Project save | N/A. Privacy: client-side only |
| T20 | Add / Download at remain 0 | PARTIAL (item (c) P2; Download gated, no charge) |
| T21 | Ctrl+P / print guard | DEFECT P1 (a) and (b) |
| T22 | Payment | PARTIAL (stops at email, $3 day pass; no card) |
| T23 | Mobile 320/360/390 | PARTIAL (overflow 9 / 17 / 0) |
| T24 | axe wcag2a/aa | PASS (0 desktop landing, 0 at 390) |
| T25 | /es locale | PARTIAL (translated H1, English drop line) |
| T26 | Official Download | N/A (remain 0; 0 uses spent; keep-min 3 held) |
| T27 | YouTube walkthrough vs live | FAIL (stale Professional pricing and name) |
