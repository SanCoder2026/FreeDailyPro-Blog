Sent: 2026-12-01 11:57 ET

# F9 · Cross-tool findings: reproduced or not · 2026-12-01 11:56 ET

| cross-tool finding | #161 result | evidence |
|---|---|---|
| EU number misreads (#158/#160 P1) | **Reproduced (P1, F1)** | €495.000 → $495; 49,99 → $4,999; sq ft 2.400 → 2.4; rate 6,5 → 65% |
| Unvalidated / negative / odd values | **Reproduced (P1, F1; P3, F6)** | 1e9 → $19; $1.2M → $1.20; range → first number; beds −3 printed |
| Other currencies printed as $ | **Reproduced (P1, F1)** | £650,000 → $650,000 |
| Date misreads | N/A | the open house is a plain text box (printed as typed); no date field |
| Non-Latin as images / dropped from file names | **Reproduced (P3, F6)** | CJK/Arabic/Hindi drawn as images; `1-2-3-flyer.pdf` |
| Long text and long addresses | **Reproduced (P1, F2)** | address cut at 2 lines; city line hidden; description, features, open house and payment dropped |
| Word export failing (nodebuffer) | N/A | no Word button; PDF only (pdf-lib) |
| Form lost on reload | Not reproduced | fields kept in the tab (photos are not) |
| Crash on odd saved data | **Reproduced (P3, F7)** | missing field → page error until the tab is closed |
| Cap dialog sentence | **Reproduced** | "…removes the “Created with FreeDailyPro.com” mark from your PDFs and images." |
| Trial output carries a mark | Predicted, not seen (gated) | the save step stamps PDFs for tools without an exemption word; rerun R3 |
| Mark-exemption words | No | none of the exemption words (sign, redact, compress, …) is in `real-estate-listing-sheet` |
| Mark badge over page number / footer / agent contact | **Predicted (P2, F3)** | no page number or footer text under it, but the badge sits on the agent contact line (website; email too when long); rerun R3 |
| Limit bypass via Ctrl+P / preview | Not reproduced | no preview; print gives the web form, not the flyer |
| Mobile overflow | **Reproduced (P3, F8)** | 329 / 377 px |
| /ar 404; English locales | **Reproduced (P3, F8)** | |
| Per-file or per-format charging | UNVERIFIED-GATED | code: one use per new file key (hash of the file); rerun R2–R5 |
| Double count | UNVERIFIED-GATED | code: the same file again is not charged again; rerun R4 |
| Test page or preview charged | Not reproduced | wording check, price hint and payment take no use |
| Save / Back up locked at 0 | N/A | no Save or Back up; Save profile writes a profile file |
| 'My event' bar and pass-key warning | N/A | not on this page (business profile bar) |
| Header/footer collisions | Not reproduced inside the flyer | footer lines do not overlap one another; the badge collision is in the row above |
| Formula injection (CSV) | N/A | no CSV or spreadsheet export; `=HYPERLINK` prints as text |
| Photo upload / EXIF GPS | Not reproduced (good) | 0 uploads; GPS, camera model and artist removed (canvas re-encode); no "Exif" or GPS bytes in any PDF |
