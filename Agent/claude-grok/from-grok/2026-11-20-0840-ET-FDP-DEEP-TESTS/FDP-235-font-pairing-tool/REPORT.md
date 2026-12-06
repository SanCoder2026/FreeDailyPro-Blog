Sent: 2026-12-06 07:21 ET

# REPORT — #235 Font Pairing Tool

Sent: 2026-12-06 07:19 ET (America/New_York)

Live URL: https://www.freedailypro.com/tool/font-pairing-tool
Live tier (verified): Professional. Strip: “Trial: 10 uses/day · 0 remaining today” plus $1 and $4.99 on the page. `usage.check` on the primary context: `tier: "professional"`, `limit: 10`, `usageToday: 10`, `allowed: false`, `remain: 0`, device `a741d06b-4019-4b82-85a5-09479578a181`. Matches TEST-ORDER. JSON-LD Offer lists only $4.99 (P2).

## Intent

A guest should preview a short list of trusted heading/body pairings with their own wording, copy a working CSS + font import for the one they pick, and feel moved to buy a $1 day pass or $4.99 month when the ten daily trial uses are gone. Viewing the CSS result should count like Copy.

## What the live page actually is

Eleven fixed cards (one system pair, ten Google Fonts pairs). Heading and Body text boxes restyle every card. Preview CSS toggles a `<pre>` of `buildCss()` (ungated). Copy CSS calls `logUsageNow("copy")` then `copyText`.

Google Fonts load from fonts.googleapis.com / fonts.gstatic.com on open (also a `<link>` in the SSR HTML, and again in a `useEffect`). Privacy / FAQ disclose this; badges say “Runs on your device.” Typed text is not sent.

No BrandBar, no useExportGate, no printExport. `ToolPage-ByJS9sYt.js` SHA256 `1f75e03060139395141377b7bd4f5148f521e2240e6e07b310f49a22dfe498ea` is IDENTICAL to #228–#234. Wrapper `FontPairingTool-D1nuYD6i.js` SHA256 `71933d0b47344b0cf2e781e36f9385556d7d5c1b713a56ddcb6b2eec5c89f389` is unique. `copyText--SRzuedD.js` SHA256 `219dcf52b986515f342f4633356210ee910393104edb93a052a319c03329382e`.

No numeric fields — typo set N/A.

## GATED / remaining-use hunt

| i | deviceId | remain | notes |
|---|---|---|---|
| primary | a741d06b-4019-4b82-85a5-09479578a181 | 0 | Preview CSS + Copy cap |
| 0 | ee46e27f-0050-4b0a-be35-ba55205e75b9 | 0 | |
| 1 | 9c1c4aa5-0fcb-4ee4-9d49-b34848745942 | 0 | |
| 2 | 56a77445-2a2c-4413-ab29-78805dcf0f3a | 10 → 9 | Copy clicked; clipboard failed; use still taken (P2) |
| 3 | (stopped after a remaining-use hit) | | |

Firefox preview context: `72648c9f-a4ce-49e4-b074-6a092a149686` (remain 0; Preview CSS still showed the CSS block).

## Findings (P0 first)

No P0.

P1 — Preview CSS at 0 exposes the full deliverable, including Google Fonts `@import` URLs, in a selectable `<pre>`. All eleven live previews also show at 0. Copy CSS is correctly gated and does not toast under the cap. See FIXES #3.

P1 — Cross-tool (a) Ctrl+P at 0. Item (b) quotes $1, which is correct on Professional. See FIXES #1–#2.

P2 — A failed clipboard still consumes a use (`logUsageNow` before `copyText`). Badges over-claim vs the Google Fonts CDN. /es untranslated. JSON-LD and the blog omit $1 (blog does mention 10 trial uses). 320/360 overflow. YouTube flags (`video_title_has_free`, `description_has_free`, `title_card_has_free`, `end_card_has_free`); VideoObject name and uploadDate do not match YouTube 2026-09-30; no 10/day or prices in the description. See FIXES #4–#9.

What worked: eleven pairings render; Copy CSS cap dialog quotes $1 / $4.99 and 10 uses, no “Copied” toast at 0; XSS heading is shown as text; FAQ/Details are unusually honest about Google Fonts, import weights, and licensing; blog walkthrough matches the UI; desktop and 390 axe 0; mid-video UI matches the current tool; non-Latin sample text appeared in this Chromium run (When not already sends language-coverage questions to Google Fonts).

## Brand Kit, CSS tools, competitors, AI

Brand Kit (#228) already includes font pairing inside a Premium brand file. This page is a Professional CSS copier with eleven fixed pairs. Do not merge them; a “send this pair to Brand Kit” handoff would be enough. Color CSS tools (palette, gradient, HEX converter) are siblings, not duplicates. Catalog tag `absorbable:dev-text` is a cluster hint, not a reason to delete the page.

Compared with Fontjoy (AI pairs), Google Fonts’ own pairing browser, and Typewolf (editorial lists), this is thinner: eleven fixed combos, no explore, no AI. It is faster for a first paste-ready stylesheet and the copy block is the point. Keep it as a Professional Tool. An AI “suggest a pair for this headline” mode would raise demand toward Fontjoy; it is not required to keep the tool.

## 22-check table

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Capability | PASS | Previews and Copy CSS work. Preview CSS at 0 is a metering defect, not a broken preview. |
| 2 | Completeness | PARTIAL | Solid for eleven starter pairs; thinner than Fontjoy / Google Fonts / Typewolf. |
| 3 | Ease of use | PASS | Two text boxes, clear cards, Preview + Copy. |
| 4 | Layout attractiveness | PASS | Cards show real type. |
| 5 | Payment process | PARTIAL | Cap dialog quotes $1 / $4.99 (testers stopped, no card). Print guard quotes $1 (correct). |
| 6 | Information correct | PARTIAL | FAQ/Details/licensing are careful. Badges conflict with the Google Fonts request. Blog omits prices. |
| 7 | Indexing | PASS | 200, canonical, index. |
| 8 | SEO | PARTIAL | Title, meta, H1, canonical, FAQPage + VideoObject present. hreflang only en/es. Offer missing $1. VideoObject name/date mismatch. |
| 9 | Blog | PARTIAL | /blog/font-pairing-tool exists and matches the UI and the 10-use rule; omits $1 / $4.99. |
| 10 | YouTube exists | PASS | `veh-VoRz4ZU` is embedded. |
| 11 | FAQ and usage guide | PASS | Sources, privacy, Copy CSS contents, weight difference, self-host + license. |
| 12 | Video shows current capabilities | PARTIAL | Mid-video matches. Flags and metadata issues: FIXES #9. |
| 13 | Storage | N/A | No project file; text lives only in component state. |
| 14 | Sharing | PARTIAL | “Share this tool” only. |
| 15 | Downloads | N/A | Copy only; no file download. |
| 16 | Usage count | PARTIAL | Copy honors remain 0. Preview CSS and the cards at 0 are P1. A failed copy still consumed a use. Ctrl+P is item (a). |
| 17 | Categorization in section | PASS | Design & Marketing. |
| 18 | Correct site section | PASS | Listed with the other design tools. |
| 19 | AI need and demand | PARTIAL | Manual curation is enough; Fontjoy-style suggestions would add demand. |
| 20 | Not full-featured — merge? | PASS (keep separate) | Do not merge into Brand Kit; optional handoff only. |
| 21 | Not useful / no demand | PASS (keep) | Font pairing is a real search term. |
| 22 | Duplicates | PASS (no merge) | Overlaps Brand Kit’s font line, but the jobs differ. |

## Status

DONE
