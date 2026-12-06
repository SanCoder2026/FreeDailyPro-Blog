Sent: 2026-12-06 12:31 ET

# REPRODUCE — #262 ACX Audiobook Checker

Guest only. Do not sign in, pay, or call `usage.*` yourself. Do not drop a file unless the strip in that exact context reads 0 remaining (the check runs on drop and will spend a use if the context is not at cap). Do not press Fix and re-check at remain 0.

## Item (a) print leak (P1-1)

1. Open https://www.freedailypro.com/tool/acx-audiobook-checker as a guest at remain 0.
2. Print (Ctrl+P) or emulate print media (a file is not required).
3. The $1 guard notice appears, but Share this tool, Quick Buy, and Open from Google Drive are still visible. See `evidence/print-at-0.jpg`.

## Item (c) PASS — drop at remain 0

1. Confirm the strip reads “0 remaining today.” If it does not, stop.
2. Drop a short audio file (this test used a 5 s WAV).
3. The Professional cap dialog opens ($4.99 / $1). The drop zone is empty again. No RMS/peak/noise table, no Fix and re-check, no download. `usage.log` is not sent. See `evidence/check-at-0.jpg`.

## Item (b) PASS

The print guard text is “Get a $1 day pass…”, which is correct on this Professional page.

## Typo set

N/A. There is no typable number field.
