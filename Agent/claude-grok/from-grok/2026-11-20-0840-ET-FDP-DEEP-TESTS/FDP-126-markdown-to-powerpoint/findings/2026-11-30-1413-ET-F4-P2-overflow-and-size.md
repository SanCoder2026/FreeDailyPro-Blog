Sent: 2026-11-30 14:13 ET

# F4 (P2): long content, very large input and file size

Generated 2026-11-30 14:13 ET. Cases A13-long, A06-tables, A14-300slides, plus scale.json. LibreOffice renders are in analysis/render.

**Overflow**
- **60 bullets:** a warning appears ("may run off the bottom"), but only about 17 of the 60 fit on the slide; the rest run off it. Nothing is split automatically.
- **Very long title (6 lines):** the title box does not shrink. It overlaps the body and runs off the top, and there is **no warning**. The warning code counts body text only.
- **31-row table:** about 15 rows are visible and the table runs off the slide, with **no warning**. Tables are left out of the fit check, and the font only drops to 12 pt above 8 rows.
- **5,000-character paragraph:** shrinks to 14 pt and still overflows; a warning is shown.
- **Long unbroken URL or word:** wraps correctly.

**Very large input (Chromium, fresh page each)**

| text | slides | page busy until the deck shows | after that |
|---|---|---|---|
| 50 KB | 63 | 2.0 s | fine |
| 100 KB | 125 | 5.9 s | fine |
| 200 KB | 247 | 14.6 s (frozen while filling) | fine |
| 400 KB | 491 | 52 s frozen; 5.44 MB deck | fine |
| 1 MB | about 1,200 | the tab stopped responding. The run was stopped after 30 s and the next page load timed out (main.log, A15) | — |

There is no size or slide limit and no warning, and each pause in typing rebuilds the whole deck. 300 slides took 4.6 s and 2.07 MB.

**Uncompressed output** (the same builder as #124/#125)
- Every part is STORED, and there are 19 folder entries (`ppt/media/` and others).
- Re-zipping with deflate:

| deck | now | deflated |
|---|---|---|
| example | 96.9 KB | 23.7 KB |
| tables | 237.6 KB | 26.3 KB |
| 300 slides | 2.07 MB | 0.76 MB |

**Fix**
- Shrink, or warn about, long titles and tall tables. Offer "split long slides" (continue on a new slide).
- Set a limit around 200 KB or 300 slides with a clear message. Build in a worker, or build only when Download is pressed.
- Write the zip with `compression:true` and no folder entries.
