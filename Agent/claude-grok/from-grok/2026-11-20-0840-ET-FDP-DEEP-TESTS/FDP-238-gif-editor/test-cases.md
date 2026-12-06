Sent: 2026-12-06 07:52 ET

# test-cases — #238 GIF Speed, Reverse & Crop

Sent: 2026-12-06 07:50 ET (America/New_York)

Reusable cases. Guest only. Scripts: `scripts/px238.mjs` (live Playwright), `scripts/unit-gifops.mjs`. Corpus files are in corpus/.

| ID | Input | Steps | Expected |
|---|---|---|---|
| T01 | Fresh remain 0 | Load the tool, read strip + `usage.check` | Professional, limit 10, remain 0, $1 / $4.99 on the strip |
| T02 | simple-4frame.gif at 0 | Upload (no Apply yet) | File row “80 x 80”; remain still 0; no GIF POST |
| T03 | Apply at 0 | Click Apply, wait for the engine | (Defect) “GIF ready” toast and a Result preview `<img>` of the finished GIF; should be locked or should take a use |
| T04 | Download GIF at 0 | Click Download GIF | Cap dialog $1 / $4.99, 10 uses; no file; no download toast |
| T05 | Ctrl+P / print CSS at 0 | `page.pdf` + Ctrl+P | Cross-tool (a); guard quotes $1 (item (b) correct here) |
| T06 | Day Pass button | Open cap, click Buy Day Pass, stop at email | Email prompt for a $1 pass; do not enter email or a card |
| T07 | typo set | Look for typable fps/delay/width/crop fields | N/A — Speed, Width and Playing are selects |
| T08 | not-a-gif.txt | Drop a `.txt` | Toast rejects; drop zone stays |
| T09 | fake.gif / png-as.gif | Drop text or a PNG named `.gif` | Should reject (currently accepted — defect) |
| T10 | Network during Apply | Watch requests | ffmpeg-core.wasm / worker are GET from jsDelivr; the GIF is not in those requests |
| T11 | /es and other locales | Open each locale | /es `lang=es` and translated chrome + drop text (core UI currently English). /ar 404 |
| T12 | 320 / 360 / 390 | Resize, upload a 40-frame GIF at 390, axe at 390 | No overflow (currently 329 / 377 / 390); axe 0 serious |
| T13 | Blog + JSON-LD + YouTube | Offer, /blog/gif-editor, embed | $1 and $4.99; a post and a current video (currently missing) |
| T14 | Remaining use (when one is available) | Apply at Normal, Download, re-download, then change Speed or Plays once and Apply again | First download takes one use; identical re-download is unmetered; a new encode is a new result. Inspect loop, frame size, and whether transparency is kept |
| T15 | Play backwards + Crop + Width 320 | On a remaining use, tick both, shrink, Apply, download | Output is reversed, cropped to the window, and no wider than 320 (even sizes) |
| T16 | Reverse memory guard | A long, large GIF with Play backwards (or unit-test `gifReverseProblem(1920,1080,30,20)`) | A message before the job starts, or a passing unit check |
| T17 | Last-frame quality | simple-4frame.gif, defaults, Apply, inspect frames | 4 frames, last frame yellow (currently red with the last marker) |
| T18 | Variable delays | variable-delay.gif, Normal, Apply | 4 frames, delays close to 50/150/300/600 ms (currently 2×500 ms) |
| T19 | Transparency | transparent-move.gif, defaults, Apply | 6 frames, transparent corners kept (passed this run) |
| T20 | Loop / width / reverse | once; width 240 on medium-320x240.gif; Play backwards | Netscape omitted vs loop 0; 240×180 and 20 frames; reversed order (passed, aside from the last-frame bug) |
| T21 | Apply fake.gif | accepted bogus .gif, Apply | Short error, no hang, no use taken (currently hung ≥180 s) |
| T22 | New / Reset options | Change Plays once, Reset, drop a new GIF | Options back to defaults (currently sticky) |
| T23 | axe desktop | axe-core wcag2a/2aa/21aa | 0 serious / critical (passed this run) |
