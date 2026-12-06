Sent: 2026-12-06 12:43 ET

# Test cases — #264 Extract Audio

Sent: 2026-12-06 12:41 ET

| ID | Case | Result |
|---|---|---|
| T1 | Live tier / prices | Professional, 10/day, $1 / $4.99 on the strip. Premium $3 / $9.99 not on this page. `usage.check` professional / limit 10 / allowed false. |
| T2 | Shell | Own ExtractAudio + shared ffmpegEngine / operations. gateAtDownload. Not VideoEditTool / useMediaJob. |
| T3 | Drop at remain 0 | Attaches the file, no `usage.log`. Audio-looking files are rejected (source/FAQ; not live-dropped). |
| T4 | Extract Audio at remain 0 | ffmpeg runs, toast “Audio extracted!”, result held back, Download gated. Remain still 0. No blob saved. Item (c) PASS. |
| T5 | Silent video at remain 0 | Message + Extract Audio disabled + “nothing was used from your trial.” No `usage.log`. |
| T6 | Typo set on Start/End | See `analysis/typos.md`. No number inputs. No crash. |
| T7 | Formats / copy | Menu lists VBR MP3, 128, 192, WAV, M4A, OGG, FLAC, Original audio. Copy/fallback documented; not live-proven on a copy-ineligible codec (keep-min). |
| T8 | Size caps | Drop zone 500 MB; engine 50 / 200 MB; YouTube frame still says 5 GB. |
| T9 | Print (a)/(b) | (a) Chromium leak (P1). (b) $1 PASS. |
| T10 | Quick Buy | Day Pass $1, email only, no card. |
| T11 | Locales | 6/6 200 with translated H1; title/description/chrome English. |
| T12 | Pair landings | Six 200 pages, same tool, banned-word titles. |
| T13 | YouTube | `-_jML77XmXc` exists, mostly current, stale 5 GB line. |
| T14 | axe / mobile | 1 serious rule, 3 nodes. Overflow at 320 and 360. |
| T15 | FAQ / Details | 9 questions; Q1 MP3-only vs Q3 full list. Privacy and first-track limit are honest. |
| T16 | Batch ZIP | Documented (5 on trial, use at download). Not live-run (spend-no-uses). |
