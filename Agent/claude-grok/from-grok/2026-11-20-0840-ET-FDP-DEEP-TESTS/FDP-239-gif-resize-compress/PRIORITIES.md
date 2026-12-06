Sent: 2026-12-06 08:02 ET

# PRIORITIES — #239

P1
- Result preview and “GIF is now …” toast at 0 remaining (full-resolution encoded GIF).
- Cross-tool Ctrl+P item (a) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md`.

P1 citation only
- Item (b): print guard quotes $1, which is correct on this Professional page.

P2
- Shared last-frame bug (byte-identical to #238).
- Shared variable-delay collapse (byte-identical to #238).
- fake.gif / png-as.gif accepted; Compress on fake.gif hangs with no error.
- Reset / New / new drop do not clear Width, Frame rate, Colours, Target.
- Loop always forever; no Playing control.
- 40-frame clip became 42 frames.
- /es English shell; JSON-LD missing $1; no blog; no YouTube; 320/360 overflow.

Owner question
- Merge with #238 into one GIF workshop (recommended). Shared engine already is one codebase.
