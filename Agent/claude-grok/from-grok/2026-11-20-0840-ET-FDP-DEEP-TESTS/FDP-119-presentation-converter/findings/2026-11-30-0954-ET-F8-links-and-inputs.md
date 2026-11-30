Sent: 2026-11-30 09:54 ET

# F8 (P2, live) Dangerous links copied into PDFs; silent and confusing inputs

Generated 2026-11-30 09:54 ET.

- X01 → PDF: the PDF keeps clickable link actions `javascript:alert("x10")`, `javascript:alert("x14")`, `vbscript:msgbox(13)`, `data:text/html,<script>…` and `https://tracker.example.com/click?id=x12`. Most viewers block them, but the converter should drop non-http(s)/mailto schemes.
- Linked (not embedded) picture `https://tracker.example.com/linked.png`: no browser request in any engine run during drop or the .pptx After preview (recheck of #114–#118 F4: not reproduced in this tool). Whether the server's LibreOffice fetches it cannot be checked without an outside canary (not allowed in this run): Q3. In odp→pptx the linked picture is dropped from the result.
- Dropping an .mp4: nothing happens, no message (the picker filter ignores it).
- Drop area says "Large files (over 50 MB) may take longer or run out of browser memory" but the limit is 30 MB and nothing runs in the browser.
- Password deck (C04): "This presentation is password-protected. Remove the password in PowerPoint first, then convert it." — **fixed** vs the "damaged" message in #114–#118. Empty / renamed-text (C01, C03): "This file is empty or damaged…" (browser). Truncated (C02): "This does not look like a presentation…" (server). All clear.
