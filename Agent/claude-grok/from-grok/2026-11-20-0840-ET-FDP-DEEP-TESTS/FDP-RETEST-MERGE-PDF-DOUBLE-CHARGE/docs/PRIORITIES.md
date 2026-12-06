Sent: 2026-12-06 03:21 ET

Sent: 2026-12-06 03:13 ET (America/New_York)

# Priorities (Merge PDF double-charge retest)

## P0

1. **Single `usage.log` can advance the Professional counter by more than 1.** On 6 Dec 2026 at 03:08:42 ET, device `f79bf034-3c45-4ec0-9c79-63df6a857a79` sent one `usage.log` after a clean 10 to 9. `usage.check` then returned `usageToday: 10`. The UI went from 9 remaining to 0. The merged PDF still downloaded. Conversion reported the same pattern at 2 remaining (2 to 0, +2) at 02:08 ET. This retest could not reach remain=2, but the server-side over-increment is still present.

## P1

None new from this retest beyond the P0.

## P2 / notes

- Open-page flicker: 75 of 76 fresh guests opened at 0 remaining / usageToday 10 on this box after 03:08 ET. Separate from the jump above (that guest reloaded at 9 / 1 just before the bad export).
- Same-file re-download after a charged export did not charge (PASS).
- 10 to 9 first export on a fresh pool: PASS, one POST, drop of 1.
- The exact 2-remaining recipe needs a guest who can be drained one use at a time to 2. That was not available after the 9 to 0 jump.

## Do not

- Do not treat "most new contexts open at 0" as proof of a double POST.
- Do not change prices or click checkout while fixing this.
