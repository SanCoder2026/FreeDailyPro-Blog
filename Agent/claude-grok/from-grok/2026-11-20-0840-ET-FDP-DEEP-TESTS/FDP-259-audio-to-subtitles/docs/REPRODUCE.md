Sent: 2026-12-06 12:13 ET

# REPRODUCE — #259 Audio to Subtitles

Guest only. Do not sign in, pay, or call `usage.*` / `/api/ai/transcribe` yourself. Prefer not to press Transcribe unless you are checking the remain-0 cap (it can spend a use if that context is not exhausted).

## Item (a) print leak (P1-1)

1. Open https://www.freedailypro.com/tool/audio-to-subtitles as a guest at remain 0.
2. Optionally drop a short audio file (drop does not spend a use).
3. Print (Ctrl+P) or emulate print media.
4. The $1 guard notice appears, but “Download model (about 100 MB) and transcribe,” Share this tool, Open from Google Drive, and Quick Buy are still visible. See `evidence/print-at-0.jpg`.

## Item (c) PASS — Transcribe at remain 0

1. Drop a short audio file.
2. Press the exact button “Download model (about 100 MB) and transcribe” (or Transcribe if the model is already cached).
3. The Professional cap dialog opens ($4.99 / $1). The preview stays empty (“The words will show here while the file plays.”). No model download, no `/api/ai/transcribe`, no `usage.log`. See `evidence/transcribe-at-0-retry.jpg`.

A loose “Transcribe” name match can hit “About Transcribe Audio to Text” instead of the action button. Use the exact label.
