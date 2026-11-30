Sent: 2026-11-30 09:54 ET

# F4 (P1, live) .ppsx, .potx and .pptm are accepted but can never be converted

Generated 2026-11-30 09:54 ET.

The file picker accepts `.pptx,.ppt,.pps,.pot,.ppsx,.potx,.pptm,.odp,.otp,.key`. On drop the page sends the file to `presentation.convert` with `to: pptx`; the server recognises it as OOXML and answers **400 "This file is already PowerPoint (.pptx). Pick a different format to convert to."** The page stops there: no target buttons, no Convert (cases I-ppsx-pdf, I-potx-pdf, I-pptm-pdf, I-pptm-pptx, J-ppsx-pdf (real slideshow content type), J-pptm-pptx, J-pptm-ppt (real macro-enabled content type)).

The message is also wrong for the user: they picked a slideshow/template/macro file and asked for nothing yet.

.pps, .pot and .otp work (converted to .pptx on drop, then PDF etc.).

Fix: for OOXML variants, treat them as .pptx locally (rename content type) or let the server accept `to: pptx` for them; for .pptm say that macros are removed.
