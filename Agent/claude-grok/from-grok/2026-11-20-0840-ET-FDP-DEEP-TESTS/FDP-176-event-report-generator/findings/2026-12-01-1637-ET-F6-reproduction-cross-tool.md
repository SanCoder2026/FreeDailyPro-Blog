Sent: 2026-12-01 16:38 ET

# Cross-tool findings (reproduced / not reproduced / N/A)

| Finding | Result on #176 |
|---|---|
| European and odd number misreads in count / price boxes | **Reproduced (P1).** Heads `1e9` → per-head $0.00 live; `4.2` treated as 4 heads. Same JS as #167 (`49,99`, `1,5` on Heads/Ticket/Capacity). Closure report itself has no numeric boxes (#165). |
| Date / time misreads; UTC today after 19:00 ET; certificate dates | **Reproduced as a default-today bug (P1), not UTC-ahead at 16:17 ET.** Certificates printed December 1, 2026; event dates are 13–14 November. `Je()` uses local `new Date()`, not `toISOString()`. |
| CSV / import quirks | **N/A on this run** for the wrap-up steps (no import on the official path). Certificate Maker can import a Name column (not spent). |
| Non-Latin names as images or dropped | **Sample was Latin-only.** Code warns that some scripts are drawn as a picture. Fatima Al-Sayed is text in the official PDF. File names are fixed. |
| Long lists / batch ZIP | **Code:** cap 500; one `logUsageNow` for the whole ZIP or the one PDF. Official download was five certificates in one PDF for **one** use. ZIP not downloaded (R2). |
| Word `nodebuffer` | **N/A** — no Word button. |
| Form lost on reload / crash on odd data | **Reproduced (#165):** venue, organiser and notes empty after reload; finance survived. No crash. |
| Cap dialog and trial mark; sign-in exemption | Mark **reproduced** on all four official trial PDFs. Cap dialog **reproduced** at 0 on Save ($3 / $9.99, mark-removal sentence for a pass). Sign-in exemption UNVERIFIED (R5). |
| Mark covering page numbers | **Not reproduced** on these short official PDFs. |
| Limit bypass via Ctrl+P | **Reproduced** — 3 Letter pages of the closure form, no mark, plus chrome and the pass-key warning. |
| My event bar, pass-key, carry, Save | **Reproduced.** Bar and pass-key warning present. Sample offsite carried to #165, #167, #168, dietary-access-summary and certificate-maker (project name and finance where those pages show it). Save locked at 0. |
| Sample | **Reproduced.** Sample offsite, 8 guests, 3 expense rows, 5 coming, unmarked attendance, $5,000 / $2,121.70 / $2,878.30. Blog correctly says the sample has no attended guests. |
| Mobile overflow, /ar 404, English locales | **Reproduced.** |
| Per-file charging; preview charged | **Partial, live:** each official PDF 1 use; five certificates in one PDF = 1 use; Copy 0 when unknown; previews uncharged in code and not spent; ZIP / re-download / CSV / Excel UNVERIFIED. |
| Header or footer collisions | Mark does not cover the short official lists. Ctrl+P includes site chrome and the pass-key warning. Closure footer also prints “Sample offsite” on the left. |
| Wrong blog or FAQ sentences | **Partial.** Official guide’s 2 uses and Copy claim are right for this Premium app and for unknown Copy. 404 slugs and missing notes/date/Save caveats (F5). Not a stale-sample bug like #175. |
