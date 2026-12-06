Sent: 2026-12-06 12:08 ET

# REPRODUCE — #258 Text to Speech

Guest only. Do not sign in, pay, spend a use, or call `usage.*` / `speech.synthesize` yourself.

## Item (a) print leak (P1-1)

1. Open https://www.freedailypro.com/tool/text-to-speech as a guest at remain 0.
2. Print (Ctrl+P) or emulate print media.
3. The notice “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.” appears (item (b) price is correct here).
4. Create audio, both Quick Buy buttons, and Share this tool are still visible. See `evidence/print-at-0.jpg`.

## Item (c) PASS — Create audio at remain 0

1. Paste any short sentence and press Create audio.
2. The Professional cap dialog opens ($4.99 / $1). No player, no Download, no toast. The page does not call `speech.synthesize` or `usage.log`. Remain stays 0. Same in Firefox. See `evidence/create-at-0.jpg` and `evidence/firefox-create-at-0.jpg`.

## Misleading chip (P2-1)

1. On first load, the chips under the blurb say “Files never stored” and “Runs on your device.”
2. Open Common questions: “Is my text stored or shared?” says the text is sent to FreeDailyPro’s voice server.

## Stale voice copy (P2-2)

1. Open the Voice menu: 13 English voices are listed (`evidence/voices-open.jpg`).
2. Open How to use it / Details: the copy still names only Amy, Lessac, Ryan and Alba, and “Four English voices.”
