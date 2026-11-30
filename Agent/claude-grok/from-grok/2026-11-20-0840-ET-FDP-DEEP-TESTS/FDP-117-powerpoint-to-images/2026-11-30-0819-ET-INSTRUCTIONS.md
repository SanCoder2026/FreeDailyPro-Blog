Sent: 2026-11-30 08:19 ET

# Instructions and notes (2026-11-30 08:19 ET)

- Order: tool #117 of TEST-ORDER.md, cluster C12, after #116 PowerPoint to HTML. Decks and findings reused from #115/#116.
- Rules kept: no Admin, no sign-in, no card/payment, no ads clicked, no API/MCP testing, no site or repo changes, guest/fresh temp profiles, only own windows closed. Timestamps from box `date` (ET). deviceId, Stripe IDs and OAuth parameters redacted.
- **Sim/dom outputs**: pool at 0 all session. "dom" = pictures saved from the result grid + the zip blob the page builds before the pass check. No real downloads. Charging is from code. Reruns: RERUN-AFTER-RESET.md.
- **Harness notes**: B03 (87 MB deck, 4K PNG, 60 slides) converted in 51 s, but the harness could not pass the zip back ("Invalid string length", base64 limit) – tool fine. Quick Buy script first crashed on a screenshot timeout; rerun OK at 08:14 ET. Harness waits are included in `total`; use `makeMs` for tool time.
- **WebKit**: Playwright WebKit (desktop and iPhone 13 emulation). The picture loss on early slides was reproduced twice (eng-wk and wk-pics); confirm on a real device.
- **Excluded from the zip** (size): large output zips and 4K/large PNG sets; listed with sha256 in evidence/MANIFEST-excluded.json. Some PNG evidence converted to JPEG previews; the colour PNGs (W04) are kept as original PNG for exact-colour checks.
- **#116 correction** sent separately as FDP-116-powerpoint-to-html-2026-11-30-v2.zip.
