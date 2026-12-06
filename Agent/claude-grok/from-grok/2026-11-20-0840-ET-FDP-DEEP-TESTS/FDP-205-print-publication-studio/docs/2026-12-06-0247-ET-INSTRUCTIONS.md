Sent: 2026-12-06 02:48 ET

Sent: 2026-12-06 02:47 ET (America/New_York)

# INSTRUCTIONS — FDP-205 Print & Publication Studio

## What this zip is

A guest-only deep test of FreeDailyPro Print & Publication Studio (`/tool/print-publication-studio`) on 6 December 2026 (America/New_York). This is a Workflow Product at **$29.99/month** with a 7-day trial. It is not covered by Professional or Premium day or monthly passes. It is a catalog/magazine **series desk** (ledger + print/web PDF packer), not a bundle of #200–#204.

## What Claude should do first

1. Read REPORT.md (22-check table, hash comparison, gating, privacy, wow/price).
2. Fix P0 (none today) then P1 in PRIORITIES.md. Highest: the cover-in-ZIP claim, page-size not applied to print/web, A5 contents drawn on A4, untranslated locales / `/ar` 404, misleading book-interior related chips, missing YouTube.
3. Use REPRODUCE.md and test-cases.md to rerun. Official packet tests need an entitled session; do not bypass the Workflow gate and do not use Admin.
4. Do not treat `official/code-replay/` as UI downloads. Those files are a geometry replay of `Ge` / `Ke` / `Qe` for findings that a guest cannot click through.

## How to retest

```bash
TZ=America/New_York
NODE_PATH=/workspace/deep/tools-env/node_modules
node scripts/px205.js
python3 scripts/replay-pdfs.py
```

Fresh guest context, `serviceWorkers: 'block'`. Stop at the Profile sign-in page. Do not enter an email, do not complete Google sign-in, do not open Stripe, do not click ads, do not use Admin.

## Layout of this pack

- `docs/` — REPORT, PRIORITIES, REPRODUCE, test-cases, INSTRUCTIONS (this file), timestamped copies
- `evidence/` — paywall, subscribe-stopped, mobile 320/360/390, locales, Firefox
- `now/run.json`, `now/205.log`
- `src/` — beautified `PrintPublicationStudio`, `WorkflowProductGate`, `auditLog`, `simplePdf`
- `live/` — page HTML, JSON-LD, selected JS (not the 1.8 MB ToolPage bundle)
- `official/code-replay/` — unlabeled-as-official packet replay + `replay-measures.json`
- `corpus/` — small letter and A5 source PDFs used by the replay
- `analysis/related-js-hashes.txt`
- `cites/` — Vellum and Reedsy fetches; Atticus origin was captcha-blocked from this box
- `scripts/px205.js`, `scripts/replay-pdfs.py`

## Constraints

- Guest only unless the owner is already entitled and has asked for a signed-in retest.
- No card, no payment, no Admin, no API/MCP, no ad clicks.
- Do not put the owner’s name in files. Do not suggest marketing lines that call the product complimentary, or that it runs with no network.
- Owner items stay questions, not legal advice. P0 first (none today).
- Do not edit a sent zip; ship a `-v2` if a correction is needed.
