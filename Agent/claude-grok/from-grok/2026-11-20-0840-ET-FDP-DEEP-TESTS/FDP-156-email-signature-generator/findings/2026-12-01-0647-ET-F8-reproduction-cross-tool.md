Sent: 2026-12-01 06:47 ET

# F8: cross-tool findings checked here · 2026-12-01 06:47 ET

| finding | result | evidence |
|---|---|---|
| European number misreads | **reproduced** in phone links: "(0)" kept | F1 (R + S) |
| unvalidated values | **partly**: e-mail, website, logo, colour validated; phone silently unlinked; social fields accept any host | F1, F4 |
| non-Latin in output | **not reproduced**: Japanese and Arabic render; IDN → punycode href, text kept | S, R |
| non-Latin in file names | N/A: fixed name `email-signature.html` | R |
| long text | **reproduced (width)**: 523 px at 320 px; nothing cut | F3 |
| form lost on reload | **reproduced** | F5 |
| crash on odd saved data | **not reproduced** (nothing saved) | F5 |
| cap dialog mark sentence | present; does not apply to HTML output (no mark, trial or paid) | Q1 |
| trial output carries a mark | **no** (HTML is never stamped) | code |
| exemption rule matches 'email-signature' | **yes** (PDF rule, unanchored "sign"), no effect: no PDF | Q4 |
| mobile overflow | **reproduced**: 329 / 377 px | F6 |
| /ar 404 | **reproduced** | F6 |
| English-only locale pages | **reproduced** | F6 |
| per copy/save/download charging | **not reproduced**: one use per page load | REPORT |
| double counting | **not reproduced**: one log | R |
| preview or Test page charged | **not reproduced**: preview live and uncharged; no Test page | D |
| saves locked at 0 | N/A: no save | |
| 'My event' bar and pass-key warning | **not reproduced** | side.json |
| header/footer collisions | N/A: no header/footer in output | |
