Sent: 2026-12-01 19:39 ET

# Scripts

All scripts live in `scripts/` of the scratch tree. They are Playwright or Python helpers for a guest session. They do not sign in, do not enter a card, and stop at an email or payment prompt.

- `math191.py` — independent recompute of line quantities. Uses the same clamp / ceil-with-epsilon and JS `Math.round` (IEEE) as `CateringQuantityCalculator-Cz2OoAhm.js`. Python’s banker’s `round` must not be used; `0.3 + 0.15 * 1.5` is `0.524999…` and becomes `0.52` in JS, not `0.53`.
- `px191-probe.js` — first live read, JS save, SEO, privacy posts, sample screenshot. The first probe in this run opened at 0 remaining (IP cap).
- `px191-follow.js` — official default CSV and Copy, sample join-up, uncharged maths matrix, Day Pass email prompt (stopped), Ctrl+P, overflow, locales.
- `px191-rapid-cap.js` — 12 rapid CSV clicks plus a slower drain, then Copy / Save. Opened at 10 remaining; after 27 files, remain was still 9.
- `px191-cap-unique.js` — attempt to charge unique head counts to reach 0. The profile opened at 0 and returned.
- `px191-cap0.js` — intended CSV / Copy / Save at 0. The profile opened at 10 (pool flicker); CSV 10→9, Copy uncharged, Save 9→8. No cap dialog.
- `stage191.py` — builds the zip under `/workspace/deep/zips/`. Official CSV is stored byte-exact (`.csv` is treated as raw). Save-project `passKey`, device ids and UUIDs are redacted. The owner’s personal name is stripped if it appears.
