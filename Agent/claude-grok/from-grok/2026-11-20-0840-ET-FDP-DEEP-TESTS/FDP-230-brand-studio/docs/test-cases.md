Sent: 2026-12-06 06:48 ET

Sent: 2026-12-06 06:45 ET

# test-cases.md — #230 Brand Studio

Scripts: `scripts/px230.mjs` (guest paywall, print, sign-in stop, axe, 320/360/390, /es, Kit/Logo ladder, Firefox). Run: `node scripts/px230.mjs` from a host that has Playwright and axe-core as in `/workspace/deep/tools-env`.

| ID | Input | Steps | Expected |
|---|---|---|---|
| T01 | Guest, tool URL | Load, wait for paywall | $29.99/month, 7-day trial, no $1/$3/$49.99 on the paywall; no desk form |
| T02 | workflowProduct.status | Read the guest payload | entitled false, trialEligible true, monthlyUsd 29.99 |
| T03 | JSON-LD SoftwareApplication | Parse Offer | price 29.99, MON; no banned word in the description |
| T04 | FAQ (5) | Read vs paywall | Kit vs Studio, local file, pack contents, makers handoff, $29.99 and 7-day trial |
| T05 | Start 7-day trial, signed out | Click CTA | /profile?returnTo=…autoBuy=workflow:brand-studio; stop, enter nothing |
| T06 | Ctrl+P / print at remain 0 on the wrapping ToolPage | Print to PDF | No day-pass print path, or the Workflow price $29.99/month |
| T07 | /es | Open locale | lang=es; paywall and CTA in Spanish |
| T08 | 320 / 360 / 390 | Resize | No overflow; axe clean |
| T09 | typo set on colour blur | `4.200` `1e9` `10-20` `49,99` `-1` `7.5` | Reject 1e9-style values; accept only # + 3/6 hex |
| T10 | Kit and Logo pages | Find Brand Studio card | Link + Workflow label + $29.99 and 7-day trial |
| T11 | Entitled desk (owner sign-in, no card in this package) | Fill a brand, Build Brand Pack | Pack matches the inventory; social SVG sizes exact; XSS escaped; QR decodes to the website or mailto; fonts named not embedded |
| T12 | Apply to my makers (entitled) | Apply, open a C36 maker | `fdp-brand-tokens-v1` / BrandBar shows the brand |
| T13 | Save / Open project (entitled) | Save .fdp-brand-studio.json, reload, Open | Round-trip; dirty flag and “only copy” notice are honest |
| T14 | Logo upload (entitled) | Local png/jpeg/webp/svg | Stays in the browser; no upload request |
| T15 | Banned-word scan | Details, FAQ, Offer, blog, video | No banned marketing word (cite flags, do not quote) |

T11–T14 are UNVERIFIED-GATED in this package.
