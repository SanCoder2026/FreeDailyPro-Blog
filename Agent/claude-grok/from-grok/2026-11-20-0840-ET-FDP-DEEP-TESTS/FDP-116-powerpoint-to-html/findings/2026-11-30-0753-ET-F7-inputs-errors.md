Sent: 2026-11-30 07:53 ET

# F7: inputs and errors

| Case | Result |
|---|---|
| .ppt (F01) | Works; uploaded to presentation.convert (705,952 B POST); disclosed |
| .odp (F02) | Works; 49,556 B POST; transitions listed |
| .key (F03) | Works; 295,733 B POST |
| .pptx, any size | No upload (largest POST 441 B) |
| Empty / truncated / renamed text (C01–C03) | "This is not a .pptx file. It may be damaged, or another kind of file renamed to .pptx." OK |
| Password deck (C04) | Same "damaged" message: wrong (P2) |
| 87 MB / 60 slides (B03/B04) | Text mode in 6 s, 38.7 MB HTML (39 pictures listed as left out); Exact look gives 34.4 MB; both open and navigate offline |
| Title box, 121 characters (T01) | Cut to 120 silently |
| Title box with markup (X03) | Escaped in `<title>` and `aria-label` |
