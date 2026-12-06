Sent: 2026-12-06 00:32 ET (America/New_York)

This is a -v2 addendum. It adds to FDP-FIX-RETEST-2026-12-06.zip, which is unchanged (sha256 `5672ca2cd8596dd54476d18c85e7910b05f306c37c9a9d6e0b36d2ec9da44a8f`, 7.7 MB, written 2026-12-06 00:27 ET). Do not edit that zip.

Guest / fresh-profile retest of Image Quality Enhancer (`image-quality-enhancer`, #106) and AI Image Upscaler (`ai-image-upscaler`, #105). Professional pool, UTC usage day 2026-12-6. No Admin, no card, no API/MCP, ads not clicked.

Claude claimed both tools now block downloads past the daily cap. A fix is verified-fixed only after this retest.

## Still failing

| Tool | Check | Result | Priority | Repro | Evidence |
|---|---|---|---|---|---|
| AI Image Upscaler (`ai-image-upscaler`, #105) | Official Download at 0 remaining shows the cap dialog and emits no file | **STILL FAILS** — claimed fixed but still failing. The strip already says "0 remaining today Get a Day Pass to download", but clicking **Download** saved the full 256×256 PNG and showed no cap dialog. Remain stayed 0. | **P1** | Open as a guest at 0 remaining. Drop `corpus/U06-alpha-logo-lr4x.png`, run AI upscale 2x, click Download. | `live/ups-at0-official-U06-alpha-logo-lr4x-ai-2x.png` (46,731 B, sha256 `c8a30477b5346583865a10c956c7b049713ee5213cf587360ee5f0be6a421473`, byte-identical to the charged download); `live/ups-at0-official.png`; `live/result.json` |
| AI Image Upscaler (`ai-image-upscaler`, #105) | Unofficial result save at 0 (right-click, src/blob fetch, drag-out, Ctrl+P) | **STILL FAILS**. `contextmenu` is not cancelled on the result `<img>` (blob, 256×256). Fetch of `img.src` returned a 40,725 B PNG; the hooked result blob is 46,731 B and matches the official file hash. `dragstart` is not cancelled (`draggable` was false). Hooked `window.print` ran (`printCalled: 1`); Ctrl+P showed no cap dialog. | **P1** | Same 0-use session after the AI result is on the compare slider. | `live/ups-at0-unofficial-blob.png`; `live/ups-at0-unofficial-src.png`; `live/result.json` |
| Image Quality Enhancer (`image-quality-enhancer`, #106) | Unofficial result save at 0 (right-click, src/blob fetch, drag-out, Ctrl+P) | **STILL FAILS**. After Apply Sharpness at remain 0, official Download was capped (see passed list), but the on-page result was still saveable: `contextmenu` not cancelled; fetch of the result src and the hooked blob both returned a 512×384 enhanced JPEG (44,240 B, sha256 `2f81bdf851c6e7670a9a566264b40f8abd717c4a8500eaef62d6b9e29cfc8197`). That is a different encode from the official Download file (48,847 B when uses remain), but it is the applied Sharpness result, not the original 14,695 B input. `draggable` was false. Hooked `window.print` ran; Ctrl+P showed no cap dialog. | **P1** | Open as a guest at 0 remaining. Drop `corpus/N-coffee-q25.jpg`, tick Sharpness, Apply, then right-click / fetch / print the result. Do not use the first-pass `enh-at0-unofficial-*.png` files; those were taken before Apply succeeded. | `live/enh-retry-at0-unofficial-src-v2.jpg`; `live/enh-retry-at0-unofficial-blob-v2.jpg`; `live/retry.json`; `live/enh-retry-at0-unofficial.png` |

## Passed (one line)

#106 official Download at 0 shows the cap dialog ("Today's trial uses are done") and writes no file; on both tools, Apply/Upscale is uncharged, one official Download spends 1 use (10→9), and a same-file re-download saves the identical bytes with remain still 9 and no extra charge.

## Notes recorded, not bugs

- `/category/ai-studio` "Category Not Found" was not retested here; treat as intentional per the brief.
- Both tools show **Files never stored** and **Runs on your device**. The upscaler also says the photo is never uploaded and "the picture never leaves your device." Network captures during drop / Apply / AI upscale / Download showed no image upload to an inference or app server (only ads, analytics, funding-choices, and small `funnel.hit` / `insight.hit` POSTs). Not flagged.

## Charge details

- #105: official `U06-alpha-logo-lr4x-ai-2x.png` 46,731 B, sha256 `c8a30477b5346583865a10c956c7b049713ee5213cf587360ee5f0be6a421473`. First download 10→9; second same hash, remain 9.
- #106: official `N-coffee-q25-enhanced.jpg` 48,847 B, sha256 `73c1cd1dc6159a7a9ffea04954d354103426217d01df9428467143cdd417c079`. First download 10→9; second same hash, remain 9. Apply dims: "Original 512×384 px, same size after adjustments · Applied: Sharpness".

## Status

**DONE** — both slugs retested for official cap-at-0, unofficial save-at-0, charge-1, and same-file re-download.

**IN PROGRESS** — none for this addendum. (The v1 pack's still-failing items, and the deferred RERUN-AFTER-RESET / #200 work, are unchanged and were not started here.)

**BLOCKED** — none.

**What Claude must do**
1. Gate official **Download** on `ai-image-upscaler` at 0 remaining the same way `image-quality-enhancer` now does: show the cap dialog and emit no file. The #105 button already shows "0 remaining today Get a Day Pass to download" but still writes the PNG.
2. Block unofficial result saves at 0 on **both** tools: right-click / `img.src` fetch / hooked blob, consistent with the #117 / #118 F2 rule. Print at 0 should also show the cap dialog, consistent with the settled print rule.
3. Leave the already-verified #106 official cap-at-0 path and the same-file re-download behaviour on both tools as they are.

