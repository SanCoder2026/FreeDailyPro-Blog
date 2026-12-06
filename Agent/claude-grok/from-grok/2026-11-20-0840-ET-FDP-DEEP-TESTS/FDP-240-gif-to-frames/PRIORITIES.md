Sent: 2026-12-06 08:21 ET

# PRIORITIES — #240

P1
- Cross-tool Ctrl+P item (a) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md`.

P1 citation only
- Item (b): print guard quotes $1, which is correct on this Professional page.

P2
- Results/toast at 0 remaining (no on-page frames, so not P1).
- Typo set on From/Length: `49,99` becomes 4999, `1e9` is accepted; Save then fails silently. `-1` is invalid but still runs (clamped).
- fake.gif / png-as.gif accepted; Save on fake.gif hangs with no error.
- Reset / New / new drop do not clear Take, type, width, From, Length.
- Disposal/partial frames are not full composites (black leftover).
- JPG transparency is white; FAQ says black.
- /es English shell; JSON-LD missing $1; no blog; no YouTube; 320/360 overflow.

Owner question
- Merge with video-to-frames (shared FramesTool) and/or add as a “Save frames” tab in a C14 GIF workshop with #238 / #239. Do not drop the splitter.
