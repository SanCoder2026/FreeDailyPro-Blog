Sent: 2026-11-30 22:41 ET

# F4 · P2 · Inputs and messages (.odp, .ppt, password, .pptm/.potx)

Generated 2026-11-30 22:41 ET. Evidence: A-chromium blobs F09, F05, P1, F01, F06, F07, W1–W4 (*.dom.txt*), log.json (POST sizes).

- **Real .odp (F09)**, which the picker accepts (`.pptx,.ppt,.odp,.zip`): "**The slide master is missing, and it holds the design of the whole presentation, so the file cannot be rebuilt.**" Wrong: it is an OpenDocument file. Should say "This is an OpenDocument presentation; use Presentation Converter to make a .pptx."
- **.ppt (F05)** and **password deck (P1)**: the same line "This is an old binary PowerPoint file (.ppt) or a password-protected presentation…". The cross-tool "password decks misreported" issue is half-fixed here: the message doesn't say which, and doesn't link Password Protect PowerPoint (Unlock), though the FAQ names it. .ppt is in the accept list but is always refused.
- **.pptm/.potx (F01, F06, F07):** toast "'F06-real.pptm' can't be used here" + Presentation Converter link. **Nothing uploaded** (largest POST 8.7 KB, an ad ping). The harness waited 155 s because no in-page message appeared.
- **Healthy .pptx named .zip/.ppt/.odp (W1–W3):** opened as .pptx and "repaired" (F1). The output name keeps the wrong extension inside: `W1-healthy-named.zip-repaired.pptx`.
- **Control-character name (W4):** handled.
