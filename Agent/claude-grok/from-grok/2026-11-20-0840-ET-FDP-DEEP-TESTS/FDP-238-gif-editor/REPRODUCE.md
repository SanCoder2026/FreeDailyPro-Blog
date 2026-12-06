Sent: 2026-12-06 07:52 ET

# REPRODUCE — #238 GIF Speed, Reverse & Crop

Sent: 2026-12-06 07:50 ET (America/New_York)

Guest / fresh profile only. Do not sign in, enter a card, or click ads. Test GIFs are in corpus/.

## P1 — Apply / preview at 0 exposes full output (FIXES #3)

1. Open https://www.freedailypro.com/tool/gif-editor in a guest profile that is already at 0 remaining Professional uses.
2. Confirm the strip shows 10 uses/day and 0 remaining, and that `usage.check` returns `tier: "professional"`, `limit: 10`, `allowed: false`.
3. Drop corpus/simple-4frame.gif (upload must not take a use and must not POST the file).
4. Click Apply. Wait until “GIF ready” appears (the first run in a browser also downloads the ~25 MB ffmpeg engine from jsDelivr).
5. Do not click Download GIF.
6. Expected: the finished GIF is not shown, and no “GIF ready” toast, until a use is taken — `ResultPreview` is written to hold when the trial is used up.
7. Actual: an `<img alt="Result preview">` of the 80×80 result is on the page, and “GIF ready: 0.00 MB” toasts. evidence/apply-at0.png sha256 b2c0b3c0461dcec7c4a252b0f2a8c6cb1000a0e3826d99a253ae0f4502bc3cf4 (Chrome device `add3ba52-512f-46af-8709-090602bed3e9`). Firefox: evidence/firefox-apply-at0-first.png.
8. Click Download GIF: the cap dialog quotes $1 / $4.99 and 10 uses; no file is saved. The “GIF ready” toast may still be visible. evidence/download-at0.png.

## P1 — Cross-tool (a) and (b) (FIXES #1–#2)

1. On the same remain-0 page, inspect document style sheets for `@media print` (or run Playwright `page.pdf`).
2. Expected: print is blocked; on Professional the guard quotes a $1 day pass.
3. Actual: the guard quotes $1 (correct). Snippet in analysis/print-guard-snippet.txt. PDF sha256 `a4d8ce0ad32725cad8d61085e2bd6eef9653d6fc4070b40546a30b97c4222197`.
4. Ctrl+P was pressed while the Download cap dialog was open, so a dedicated Ctrl+P dialog was not isolated. Cite the consolidated list.

## P2 — Bogus .gif (FIXES #4)

1. On the drop zone, send corpus/not-a-gif.txt: a toast rejects it and the drop zone stays.
2. Send corpus/fake.gif (plain text, `.gif` name): the editor accepts it, shows “fake.gif - 0.00 MB” and a broken “Your GIF”, and leaves Apply enabled. evidence/fake-gif-accepted.png.
3. Reset, send corpus/png-as.gif: a file row appears (`hasFileRow` true in evidence/px238-results.json).

## P2 — Locales, JSON-LD, blog, mobile, video (FIXES #5–#8)

1. /es: `lang="es"` but title, H1 and drop text stay English. evidence/locale-es.png. /fr /de /pt /hi → 200; /ar → 404.
2. SoftwareApplication `offers.price` is `"4.99"` only. /blog/gif-editor and the other slugs in youtube/video-flags.json return 404. No YouTube embed.
3. Resize to 320 / 360: scrollWidth 329 / 377. evidence/mobile-320.png.
4. Under the controls, the helper says 0.1x to 8x; the Speed select and the FAQ are 0.25x to 4x.

## P2 — Last frame, variable delays, fake Apply hang, sticky options (FIXES #9–#12)

1. Last frame: drop corpus/simple-4frame.gif, leave defaults, Apply. The remain-0 Result preview GIF (evidence/outputs-isolated/out2-default.gif, sha256 73b951ac0914435096305c015206335d58c048c71cfcc4a46a183dbcd36cdc29) is red / green / blue / red-with-the-last-marker, not yellow. sheet-out2-default.gif.png. Play backwards (after setting controls back to defaults) is yellow / blue / green / yellow (sheet-out2-reverse.gif.png).
2. Variable delays: drop corpus/variable-delay.gif, defaults, Apply. Source delays are 50 / 150 / 300 / 600 ms (4 frames, 1100 ms). Output is 2 frames at 500 / 500 ms. sheet-out2-variable.gif.png.
3. fake.gif Apply: accept corpus/fake.gif, click Apply. No alert and no “GIF ready” toast for at least 180 s (analysis/px238-outputs.json). A taken use could not be checked (remain already 0).
4. Sticky options: set Plays once, click Reset or New, drop another GIF. Playing is still “Plays once” (`handleFiles` only resets Crop). The first, un-isolated output run in evidence/outputs/ inherited leftover options.

Loop, width, reverse (aside from the last frame) and transparency were also measured from these remain-0 preview GIFs. Official DownloadButton bytes and same-file re-download still need a context with remain > 0. `scripts/unit-gifops.mjs` covers the edit helpers, including rejection of `1e9` and `-1` speeds in `checkGifEdit`. `scripts/px238-outputs-isolated.mjs` re-applies each case after forcing defaults.
