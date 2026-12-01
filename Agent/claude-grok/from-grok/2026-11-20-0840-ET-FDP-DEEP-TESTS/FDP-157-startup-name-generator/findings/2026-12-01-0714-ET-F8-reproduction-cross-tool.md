Sent: 2026-12-01 07:15 ET

# F8: cross-tool findings checked here · 2026-12-01 07:14 ET

| finding | result | evidence |
|---|---|---|
| unvalidated, empty or odd input | **reproduced (silent changes)**: 4th word dropped, 20-letter cut, emoji/symbols removed; empty and spaces get a clear message | F5, D1, D3 |
| non-Latin input and output | **reproduced**: no names for CJK, Cyrillic, Arabic, Devanagari | F1 |
| long text | **reproduced**: cut on input; names cut with "…" at 360 px | F5 |
| form lost on reload | **reproduced** | F6 |
| crash on odd saved data | **not reproduced** (nothing saved) | |
| cap dialog sentence | present; mentions the PDF/image mark, which never applies to text output | Q1 |
| mark exemption ('sign' rule) | **not reproduced**: the id matches neither rule; no mark on text either way | code |
| mobile overflow | **reproduced**: 329 / 377 px | F7 |
| /ar 404 | **reproduced** | F7 |
| English-only locale pages | **reproduced** | F7 |
| charging per generate/copy/save/download | **not reproduced**: one use per page load on the first copy; generating takes no use | REPORT |
| double counting | **not reproduced** | R |
| preview charged | **not reproduced**: live list uncharged | R4 |
| saves locked at 0 | N/A: no save | |
| 'My event' bar and pass-key warning | **not reproduced** | side.json |
| header/footer collisions | N/A: no file | |
