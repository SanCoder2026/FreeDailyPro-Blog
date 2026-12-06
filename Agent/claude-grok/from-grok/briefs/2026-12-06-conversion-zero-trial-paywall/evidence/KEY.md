# Evidence index

Captured Sunday, December 6, 2026, America/New_York (EST), signed out, fresh headless Chrome. No payment clicks, no email typed, no Stripe session.

## Professional Tool — Merge PDF (`/tool/merge-pdf`)

| File | What it shows |
|---|---|
| `pro/00-open.png` | Fresh profile, `Trial: 10 uses/day · 10 remaining today` |
| `pro/before-export-rem2-cycle8.png` | Strip at 2 remaining, just before the export that jumped to 0 |
| `pro/after-export-from-2.png` | After that export: file still produced (`PDFs merged successfully!`), strip already `0 remaining today Get a Day Pass to download` |
| `pro/zero-desktop-dialog.png` / `zero-desktop-dialog.txt` | Limit-hit paywall at 0, desktop |
| `pro/zero-desktop-viewport.png` | Paywall over the still-present files (`a.pdf`, `b.pdf`) and Download |
| `pro/zero-after-escape.png` | After Escape: work kept; Day Pass chip beside Download |
| `pro/zero-inline-cap-message.png` | In-page message after a blocked download: work kept, resets at midnight UTC |
| `pro/zero-page-top.png` | Landing at 0 *before* a blocked download: strip shows 0, but the midnight/work-kept message is not yet on the page |
| `pro/zero-mobile-dialog.png` / `zero-mobile-viewport.png` | Same paywall at 390px |
| `pro/split-pdf-after-pro-zero.png` | Shared Professional pool: Split PDF also at 0 |
| `pro/sign-pdf-after-pro-zero-same-profile.png` | Sign PDF on the same profile already at 0 Premium remaining |

## Premium Application — Sign PDF (`/tool/sign-pdf`)

| File | What it shows |
|---|---|
| `premium/00-open.png` / `00-open-followup.png` | Fresh profile already at `Trial: 2 uses/day · 0 remaining today` (Premium pool already exhausted on this box/network) |
| `premium/zero-desktop-v2-dialog.png` / `zero-desktop-v2-dialog.txt` | Limit-hit paywall at 0, desktop, $9.99 / $3 |
| `premium/zero-desktop-v2-viewport.png` | Paywall over the still-present document and Download Signed PDF |
| `premium/zero-after-escape-v2.png` / `zero-after-escape-v2-body.txt` | After Escape: work kept; same midnight UTC in-page message |
| `premium/zero-mobile-dialog.png` / `zero-mobile-viewport.png` | Same paywall at 390px |
| `premium/resume-open.png` | Resume Builder, also already at 0 remaining (separate confirmation of the Premium pool) |

## Logs

- `results.json`, `runtime.log` — full Professional exhaustion, 2→0 checkpoint, network `usage.log` / `usage.check`
- `followup-results.json`, `followup.log` — in-page cap banner recapture
- `premium/premium-retry.json`, `premium-retry.log` — Premium paywall capture
- `shared/a.pdf`, `shared/b.pdf` — fixtures
