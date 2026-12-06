Sent: 2026-12-06 12:54 ET

# Test cases — #266 Ringtone Maker

Sent: 2026-12-06 12:53 ET

| ID | Case | Result |
|---|---|---|
| T1 | Live tier / prices | Professional, 10/day, $1 / $4.99 on the strip. Premium $3 / $9.99 not on this page. `usage.check` professional / limit 10 / allowed false. |
| T2 | Shell | Own RingtoneMaker + shared ffmpegEngine / `trimAudioSegment`. gateAtDownload. Not VideoEditTool / useMediaJob. |
| T3 | Drop at remain 0 | Attaches the file, no `usage.log`. `accept="audio/*"`. |
| T4 | Formats / caps | iPhone M4R (AAC 192k); Android MP3 (lame q=2); no OGG. Cap 60 s both. Presets as in `analysis/length-caps.md`. Default 30 / fade 0.5 in / 1 out. |
| T5 | Play selection at 0 | Local HTML audio; remain still 0; no `usage.log`. |
| T6 | Make ringtone at remain 0 | ffmpeg runs, toast “Ringtone ready”, Download M4R Day-Pass gated, only the source 70 s player in the DOM. Remain still 0. No blob. Item (c) PASS. |
| T7 | Typo set | N/A. No typable start/end/fade (range + selects). |
| T8 | Install copy | FAQ / How / Tips honest (Finder, Apple Devices, GarageBand). “When not” says it does not install on the phone. PASS. |
| T9 | Copy conflicts | Limitations still say 30 s (P2-1). YouTube About still says 40 s (P2-2). |
| T10 | Print (a)/(b) | (a) Chromium leak (P1). (b) $1 PASS. |
| T11 | Quick Buy | Day Pass $1, email only, no card. |
| T12 | Locales | 6/6 200; H1 and title remain English. |
| T13 | Blog / FAQ | Blog 200, 24 Oct 2026, 1-minute cap, omits prices. FAQ 5 questions, honest. |
| T14 | axe / mobile | 0 axe violations. Overflow at 320 and 360. |
