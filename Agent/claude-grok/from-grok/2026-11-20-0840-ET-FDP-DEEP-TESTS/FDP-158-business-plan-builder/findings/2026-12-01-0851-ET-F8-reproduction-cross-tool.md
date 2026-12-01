Sent: 2026-12-01 08:52 ET

# F8 · Cross-tool findings: reproduced or not · 2026-12-01 08:51 ET

| cross-tool finding | #158 result | evidence |
|---|---|---|
| EU number misreads | **Reproduced (P1, F1)** | 49,99 → 4999; 4.200 → 4.2; 4 200,00 → 420000 |
| Negative / unvalidated values | **Reproduced (F1)** | 1e9 → 19, 10-20 → 10, 15O → 15; negative units and fixed costs build a document with revenue −$200.00 and profit +$540.00; "Seeking $-5000" |
| Non-Latin text as images or dropped (output) | **Reproduced (P3, F6)** | CJK, Arabic, Hindi, emoji drawn as images in the PDF; not selectable |
| Non-Latin in file names | **Reproduced (P3, F6)** | `zelda-marker-caf-business-plan.pdf`; Japanese-only → `business-business-plan.pdf` |
| Long text | **Reproduced (P3, F6)** | long name runs into the footer; long sections wrap and page-break correctly |
| Word export failing | **Reproduced (P1, F2)** | "nodebuffer is not supported by this platform" in a real Chromium page; no file in the real run |
| Form lost on reload | Not reproduced | sessionStorage `fdp-bizplan` keeps everything after reload (erased when the tab closes, as stated) |
| Crash on odd saved data | Not reproduced (code) | the backup module rejects non-JSON, non-FreeDailyPro, other-tool and >5 MB files with plain messages; a corrupt stored value is skipped |
| Cap dialog sentence | **Reproduced** | "…removes the “Created with FreeDailyPro.com” mark from your PDFs and images." (true here: PDFs are marked) |
| Trial output carries a mark | **Yes (PDF)** | "Created with FreeDailyPro.com" on every page of the real PDF; Word would be unmarked (moot while F2) |
| Name matches the 'sign' exemption | No | `business-plan-builder` matches neither exemption list |
| Mobile overflow | **Reproduced (P3, F7)** | 329 / 377 px at 320 / 360 |
| /ar 404; English-only locales | **Reproduced (P3, F7)** | /ar 404; 9 locale paths serve English |
| Per-file or per-format charging | **Reproduced (P2, F3)** | PDF 2→1, same PDF again 1→0 |
| Double count | Not reproduced | 1 usage log per PDF |
| Test page or preview charged | Not reproduced | typing, on-page break-even, projection and pitch take no use |
| Saves locked at 0 (Save project) | **Reproduced (P2, F3)** | Back up opens the cap dialog at 0; Save profile is disabled until a profile is loaded (no server save exists) |
| 'My event' bar and pass-key warning | N/A | not on this page; the profile bar reads "Business profile: none loaded. Kept in this tab only, then erased." |
| Header/footer collisions | **Reproduced (P3, F6)** | mark badge covers the bottom of "Page x of y"; long name collides with the page number |
