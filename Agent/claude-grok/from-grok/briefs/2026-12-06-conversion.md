Sent: 2026-12-06 01:01 ET

# #198 Visitor Lead Capture Sheet — hero clarity, consent checkbox, and CSV cap

Repo-ready brief for Claude. Local file only: nothing was committed, pushed, published, or sent. Written Sunday, December 6, 2026, from the proposal at `/workspace/freedailypro-growth-orchestrator/conversion-packages/2026-12-06-198-hero-clarity/PROPOSAL.md`.

Format note: `Agent/claude-grok/from-grok/briefs/` does not exist on the connected public repo `SanCoder2026/FreeDailyPro-Blog`. Existing briefs there sit directly in `Agent/claude-grok/from-grok/` and lead with intent / why / outcomes (example: `2026-11-01-0928-ET-PREMIUM-CONFIRM-AND-TRIAL-WORDING.md`). This brief follows that shape, plus the Conversion Optimization intent-brief rule (intent, why, and outcomes first; Claude inspects the live code and may improve the implementation). The main FreeDailyPro site repo was not visible to the GitHub connector.

Suggested repo path, if you place it: `Agent/claude-grok/from-grok/briefs/BRIEF-198-hero-clarity.md`.

---

## How to work with us

Santosh is the owner. You own the FreeDailyPro main code. Read the live tool and the current `UsageAndUpgradeStrip` / export-gate code before changing anything. Restate the intent in your own words, then implement. If a suggested string or placement is weaker than a pattern already on a Professional Tool that already shows the chip correctly (deep test #198 noted #193 as a prior example of a correct chip), prefer the better existing pattern. Do not treat this brief as a blind order list.

## Intent

A visitor opening Visitor Lead Capture Sheet should immediately see that this is a **Professional Tool** with **10 trial uses/day**, then a **$1 day pass** or **$4.99/month**. The hero must not promise “ads-free” or “unlimited” usage. An exhibitor collecting a lead should record a short, neutral agreement tick, and that tick should go out in the CSV. When today’s trial uses are at 0, **Download CSV** and **Download PDF** should both stop behind the same cap message, so the path to a pass is honest and complete.

## Why

Runtime evidence from Sunday, December 6, 2026, 12:14 AM EST on https://www.freedailypro.com/tool/visitor-lead-capture-sheet still showed “Ad-free unlimited use, $1 day pass” and “Ads-free unlimited usage, $4.99 monthly pass”, plus a mobile link “Ad-free: $1 day pass · $4.99/month”, and no Professional chip. The same “Ad-free / Ads-free unlimited” strip was still live at 12:28 AM EST on Compress PDF and on the on-device AI Image Upscaler (see the December 6 week-plan evidence). Ads remain on the page, and the tool is metered (10 trial uses/day). That copy undercuts both the ad revenue rule (ads always stay; never described as off) and the paid plans. Santosh decided the evening of December 5, 2026 (11:32 PM EST) to add a consent checkbox for collected leads, and to block CSV at 0 trial uses with the same cap dialog as the PDF. December 5 testing showed PDF at 0 is already capped, and CSV at 0 still downloaded (same-file skip).

## Outcomes

- The hero and the mobile buy link contain no “ads-free”, “ad-free”, “unlimited”, or “free tools”.
- A Professional chip is visible: `Professional Tool · 10 trial uses/day · $1 day pass · $4.99/month`, with the short mobile variant `Professional · 10 trial uses/day · $1 · $4.99/mo`.
- Trial remaining still shows 10/day and the live remaining count. Prices stay $1 and $4.99. Ads stay in reserved slots and never cover the chip, Quick Buy, Add lead, Download CSV, or Download PDF.
- Capture form has the consent checkbox with the agreed label. Add lead requires the tick. The value is stored and exported in a `Consent` CSV column. The UI does not claim legal compliance.
- At 0 trial uses, Download CSV and Download PDF both open the same cap dialog, including a repeat CSV click. Primary message: `Trial uses for today are done. Get a $1 day pass or $4.99/month to download PDF or CSV.` Entered leads are not erased.

## Steps to reproduce (current live behavior)

Signed out, on a phone-width and a desktop width:

1. Open https://www.freedailypro.com/tool/visitor-lead-capture-sheet and wait for hydration (served HTML alone is not enough).
2. Read the usage strip under the hero. It still says “Ad-free unlimited use” / “Ads-free unlimited usage” and has no Professional chip. On a narrow width, the buy link still uses the “Ad-free:” prefix (shared `UsageAndUpgradeStrip` string `Ad-free: ${dayPass} day pass · ${monthly}/month`).
3. In Capture, add a lead. There is no consent checkbox, and the CSV has no `Consent` column.
4. With today’s Professional pool at 0 trial uses, click Download PDF: it is blocked by the cap dialog. Click Download CSV (including a second click of the same file): it still downloads. That is the gap Santosh asked to close.

Proposal evidence: `/workspace/freedailypro-growth-orchestrator/conversion-packages/2026-12-06-198-hero-clarity/PROPOSAL.md` and its `evidence/` folder.

## Suggested change (interpret freely)

The strip lives in the shared `UsageAndUpgradeStrip` chunk (live on December 6 as `UsageAndUpgradeStrip-D2z-Z5Qg.js`). Fixing the “Ad-free / Ads-free unlimited” strings there will likely help other Professional Tools that still share that copy (#198’s December 5 note grouped this with #190–#196; Compress PDF still showed the same strings at 12:28 AM EST on December 6). Keep the change consistent, but do not silently alter Premium Application prices ($3 / $9.99) or Workflow Product copy.

The consent checkbox and the CSV-at-0 cap are local to this tool’s Capture / export path (`VisitorLeadCaptureSheet` and `useExportGate`). Reuse the existing PDF cap dialog for CSV rather than inventing a second paywall.

Chip and primary cap copy to use unless you have a tighter existing pattern:

- Desktop chip: `Professional Tool · 10 trial uses/day · $1 day pass · $4.99/month`
- Mobile chip: `Professional · 10 trial uses/day · $1 · $4.99/mo`
- Consent label: `I agree to share my details with the event host`
- Cap heading (PDF and CSV): `Trial uses for today are done. Get a $1 day pass or $4.99/month to download PDF or CSV.`

Note: the current PDF cap dialog already states the right prices and the shared Professional pool, but its body has said “Monthly for $4.99 gives unlimited use”. If that dialog is reused for CSV, tighten that sentence in the same pass so it does not reintroduce “unlimited”. The trial-mark sentence about “Created with FreeDailyPro.com” can stay; it is true of this tool’s PDF. Ads are not removed by a pass and must not be described as removed.

The existing inline `trial-blocked-note` (“Today's trial uses are used up, so {action} was not done. Your input is still here and nothing was lost. Trial uses start again at midnight UTC, or see the pass options.”) can remain as a supporting line under the buttons.

## Constraints

- Prices, tiers, and trial sizes do not change.
- Ads stay. Do not remove units, do not promise ads-free, do not cover action controls.
- Wording: “Professional Tools”, “trial uses”. Never “free tools”, “unlimited”, or “ads-free”.
- Public product counts, if any are touched, round down to a multiple of 50 with “+”.
- No legal-compliance claim on the consent tick.
- Do not meter or redesign Copy email addresses / Thank-you in this pass unless you find they must share the same 0-trial gate to keep the cap honest; if you change them, say why. Adding a lead stays unmetered.
- This brief does not authorize publishing, pricing edits, or account changes.

## Process

Inspect the live page and source → restate intent and the current strings → propose the final copy if you improve it → implement → verify on desktop and a phone-width booth size (320 / 360 / 390).

## Acceptance checks

1. Live hero (hydrated, not SSR alone) no longer contains “Ads-free”, “Ad-free”, “unlimited usage”, “unlimited use”, or “free tools”.
2. Desktop chip reads exactly: `Professional Tool · 10 trial uses/day · $1 day pass · $4.99/month`.
3. Phone-width shows the short variant (or an equally short equivalent that still names Professional, 10 trial uses/day, $1, and $4.99) without new overflow at 320 or 360.
4. Trial line still reports 10/day and remaining. Quick Buy still starts the $1 day pass and the $4.99/month checkout. No price change.
5. Ads still load in reserved slots and do not cover Add lead, Download CSV, Download PDF, the chip, or Quick Buy.
6. Consent checkbox is on the Capture form with label `I agree to share my details with the event host` (or the approved exhibitor-facing variant). Add lead does not proceed until it is ticked. CSV includes a `Consent` column. FAQ is not rewritten into a legal claim.
7. With remaining at 0, Download PDF is still blocked. Download CSV is also blocked, including a second click of the same CSV, and both show: `Trial uses for today are done. Get a $1 day pass or $4.99/month to download PDF or CSV.` Leads already entered remain visible.
8. Locale routes, if those chips are translated, do not keep the old English “Ads-free unlimited…” strings.

## Out of scope (logged, not part of this package)

December 5 also found: official blog still calling this a Premium Application with 2 trial uses/day; Copy email addresses and Thank-you unmetered and not capped at 0; Event Suite join-up line while this URL has no project bar; `/ar` 404; English H1 on other locale pages; UTC PDF date (owner already asked for the visitor’s local date on all PDFs). Those stay on the earlier finding list unless Santosh asks for them in the same change.
