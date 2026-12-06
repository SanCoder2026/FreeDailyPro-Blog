Sent: 2026-12-06 10:15 ET

# Test cases — #245 Video Studio

| ID | Case | Result |
|---|---|---|
| T1 | Live load, Premium 2/day, $3, $9.99, not Workflow, not GATED | PASS |
| T2 | Default Square encode, H.264+AAC, 1080×1080, ~2 s | PASS (19/20 frames on default; 20/20 with new audio) |
| T3 | Pipeline: Title + logo + music, one encode | PASS |
| T4 | Odd 321×241 input | PASS (scaled to even 1080) |
| T5 | 90° display-matrix input | PASS encode; autorotation not visually separable on a solid-colour source after blur-fit |
| T6 | fake.mp4 hang / charge | PARTIAL (fails quickly, no hang, no log; wrong toast) |
| T7 | not-a-video.txt | PASS (rejected) |
| T8 | Typo set on overlay + audio numbers | PARTIAL (gate works; parse quirks) |
| T9 | Custom size typo | N/A (preset fixedSize) |
| T10 | Reset | PARTIAL (file/overlays/audio clear; preset sticky) |
| T11 | Project save | N/A (none). Privacy: client-side only |
| T12 | Make / preview at remain 0 | DEFECT P1 (playable MP4 + toast) |
| T13 | Download at 0 and re-download | PASS (gated, no charge) |
| T14 | Ctrl+P at 0 | DEFECT P1 (a) |
| T15 | Print guard amount on Premium | DEFECT P1 (b) quotes $1 |
| T16 | Payment | PARTIAL (stops at email, $3 day pass; no card) |
| T17 | Mobile 320/360/390 | PARTIAL (overflow 9 / 17 / 0) |
| T18 | axe wcag2a/aa | PASS (0 desktop landing, 0 at 390) |
| T19 | /es locale | PARTIAL (lang=es, English H1 and drop line) |
| T20 | Firefox Square encode | PASS (identical bytes to Chrome) |
| T21 | Official Download | N/A (remain 0 on every context; 0 uses spent; keep-min 3 held) |
| T22 | Usage-counter oddity | OBSERVATION (fresh devices also 0; see FIXES) |
