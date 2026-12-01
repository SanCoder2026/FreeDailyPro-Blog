Sent: 2026-12-01 11:05 ET

# F7 · Cross-tool findings: reproduced or not · 2026-12-01 11:04 ET

| cross-tool finding | #160 result | evidence |
|---|---|---|
| EU number misreads | **Reproduced (P1, F1)** | 49,99 → $4,999.00; €3.500 → $3.50; 1.200,50 € → $0.00 |
| Unvalidated / negative / odd values | **Reproduced (P1, F1; P3, F5)** | -$200 added as +$200; 1e9 → 9; 10-20 → 20; valid days "-1e5,5" → 155 |
| Date misreads | Not reproduced on the page (date box, ISO output); the builder prints an impossible date only if one reaches it (P3, F5) |
| Non-Latin as images (output) | **Reproduced (P3, F5)** | PDF draws CJK/Arabic/Hindi as images; Word keeps text |
| Non-Latin in file names | **Reproduced (P3, F5)** | `proposal-client.docx` for a Japanese-only client |
| Long text | **Reproduced (P3, F5)** | subtitle and long link run off the page |
| Word export failing (nodebuffer) | Not reproduced | this tool's Word builder uses `Packer.toBlob`; it builds 9–11 KB .docx files in a live page (sim) |
| Form lost on reload | **Reproduced (P3, F4)** | |
| Crash on odd saved data | N/A | nothing saved; profile only holds a name |
| Cap dialog sentence | **Reproduced** | "…removes the “Created with FreeDailyPro.com” mark from your PDFs and images." |
| Trial output carries a mark | Predicted, not seen (gated) | the save step stamps PDFs and images for tools not on the exemption lists; Word is not stamped; rerun R3 |
| Mark-exemption words | No | `proposal-builder` matches neither exemption list |
| Mark badge over page number/footer | N/A | the document has no footer or page numbers, so the mark cannot cover one |
| Limit bypass via Ctrl+P / preview | Not reproduced (P3 note) | print gives the web page with the preview cut off; no print stylesheet; on-screen preview text is copyable |
| Mobile overflow | **Reproduced (P3, F6)** | 329 / 377 px |
| /ar 404; English locales | **Reproduced (P3, F6)** | |
| Per-file or per-format charging | UNVERIFIED-GATED | code: one use per new file key (hash of the file); rerun R2–R6 |
| Double count | UNVERIFIED-GATED | code: the same file again is keyed "free"; rerun R4–R5 |
| Test page or preview charged | Not reproduced | Preview takes no use |
| Save / Back up locked at 0 | N/A | no save or backup; Save profile disabled until a profile is loaded |
| 'My event' bar and pass-key warning | N/A | not on this page (business profile bar instead) |
| Header/footer collisions | Not reproduced | the document has no header or footer |
