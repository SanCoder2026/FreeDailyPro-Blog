Sent: 2026-12-06 01:50 ET

Sent: 2026-12-06 01:48 ET (America/New_York)

# REPRODUCE — #202 Copyright Page Maker (rebuilt)

URL: https://www.freedailypro.com/tool/copyright-page-maker  
Guest profile, `serviceWorkers: 'block'`, timezone America/New_York. No Admin, no payment, no ads clicks.

## F1 Non-978 13-digit “ISBN”
1. Enter a title and author so the preview can build.
2. In ISBN 1 type `5012345678900`.
3. The field says “Check digit passes.”
4. The preview / `preview-unmarked-non978-ean-6x9.pdf` prints `Paperback ISBN: 5012345678900`.
5. International ISBN Agency Users’ Manual §4.1: prefix is 978 or 979. The same rule already lives in `isbnChecker.ts` but is not used by this form. See `analysis/cites.txt`.

## F2 Failed check digit still exportable
1. With a valid title, author and year, type `978-0-306-40615-8` (bad check digit) or `7.5`.
2. Notice: “Check digit does not match. Check for a typo.”
3. Download PDF remains enabled (`disabled=false` on the bad checksum in this run). `validateCopyright` only warns. `preview-unmarked-isbn-typo-7.5-6x9.pdf` prints `Paperback ISBN: 7.5`.

## F3 Trial mark
1. On a guest with remaining uses, fill the official River Clock form (good ISBN) and click Download PDF. This run: remain 2→1, file `trial-download-river-clock-6x9.pdf`.
2. Badge `Created with FreeDailyPro.com` is at the bottom right: 16.24 pt (0.226 in) from the right trim, 13.88 pt (0.193 in) from the bottom (both < 0.25 in). See `analysis/renders/trial-1.png` and `analysis/measure.json`.
3. Re-download the same file: remain 1→1, identical sha256 `9970b001b208c8ddc2a2e3556121e2778fc506075a8eecf5e2282bbd8f600a93`.

## F4 Ctrl+P at 0
1. At remain 0, fill title and author so a preview exists.
2. Download PDF: cap modal with $3 / $9.99, no file (`live/cap/download-at-0.png`).
3. Copy text: cap modal (`live/cap/copy-at-0.png`).
4. Dismiss, press Ctrl+P: no cap modal in `live/cap/ctrl-p-at-0.png`.

## Year typo
In Copyright year, `4.200`, `1e9`, `10-20`, `49,99`, `-1`, `7.5` are rejected (“Write the year as four digits…”). `2028` / `1899` rejected on range 1900–2027. `2024-2026` and `2026` accepted. Remain unchanged (2→2 on this run).

## Hunt note
UTC day `2026-12-6`. Probe remain 0. First hunt of 8: `[0, 0, 2, 2, 0, 0, 0, 0]`. Follow hunt of 3: `[0, 0, 2]`. Work used the remain-2 guest.
