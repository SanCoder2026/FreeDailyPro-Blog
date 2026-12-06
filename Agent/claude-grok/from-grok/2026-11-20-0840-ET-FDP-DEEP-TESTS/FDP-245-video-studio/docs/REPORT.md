Sent: 2026-12-06 10:15 ET

# REPORT — #245 Video Studio

**Status: DONE**

Sent: 2026-12-06 10:15 ET
URL: https://www.freedailypro.com/tool/video-studio
Live tier: Premium, 2 trial uses/day, $3 day pass, $9.99/month (not a Workflow plan; not GATED)
Cluster: C17 (TEST-ORDER). Functionally a one-encode workshop over #251 Reframe & Resize, #244 Add Text & Logo, #247 Add Audio.

## P1s
1. Ctrl+P at remain 0 — cross-tool (a), consolidated list `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and addendum `FDP-FIXES-ADDENDUM-219-239`. Print PDF sha256 `a4b768798fd1637b80d7004ba30e23c61599a1bed91b06b40904bfb612de3ab7` (12,885 bytes).
2. Print guard quotes $1 on this Premium page — cross-tool (b). Should quote $3. The cap dialog and the trial strip correctly say $3 / $9.99.
3. Playable ResultPreview + “Video ready” toast at remain 0. Chrome and Firefox produced the same 33,380-byte 1080×1080 MP4, sha256 `46f88ac01b2b4348c0df454aa777784f639ffded5545231bcdc812a5e468e087`. Download at 0 is gated and does not charge; a same-file re-download also does not charge. The leftover ready toast can sit under the cap dialog.

Official Download was not taken: every context, including brand-new devices, opened at remain 0. 0 uses spent; keep-min 3 held.

## Usage-counter observation (not proven)
Hunt devices `eb1b6bf0-…` (9 Professional uses left at 08:35 ET) and `f3e2fdb3-…` (9 left at 09:51 ET) later read remain 0 / usageToday 10 with no spends from those ids. A fresh-context recheck at 10:08 ET and again at 10:13 ET (about five minutes idle, no action) showed:

- Fresh Professional devices already at remain 0 / usageToday 10 / limit 10.
- Fresh Premium devices already at remain 0 / usageToday 2 / limit 2.
- Both hunt devices matched those exhausted pools, still carrying their original device ids.
- t1 was unchanged; new device ids at t1 were also already at 0.

`usage.check` is a GET with only `toolId` + `deviceId` in the query. No POST body, no Cookie header on the call, no fingerprint or `x-device-id` / `x-forwarded-for` request headers. Observation: the daily Professional (10) and Premium (2) pools appear to be keyed on a network-level signal (most likely this box’s shared egress IP) as well as the device id.

## 22-check (short)
1 Capability PARTIAL · 2 Completeness PARTIAL · 3 Ease of use PASS · 4 Layout PASS · 5 Payment PARTIAL (email stop; print (b) P1) · 6 Information PARTIAL · 7 Indexing PASS · 8 SEO PARTIAL · 9 Blog FAIL (404s) · 10 YouTube FAIL (no catalog entry / no VideoObject) · 11 FAQ PASS · 12 Video review N/A · 13 Storage PARTIAL (no project save; client-side only) · 14 Sharing PARTIAL · 15 Downloads PARTIAL (gated at 0; official N/A) · 16 Usage count PARTIAL (preview P1; counter observation) · 17 Categorization PASS (Video Tools) · 18 Section PARTIAL (C17 vs video-edit suite — owner question) · 19 AI PARTIAL (auto-captions / auto-reframe demand) · 20 Merge PARTIAL (keep the three single tools) · 21 Useful PASS (Premium vs Professional is an owner question) · 22 Duplicates PARTIAL (combined workshop, not a duplicate).

P2 also: typo typography; Reset leaves the preset sticky; overflow 9 / 17 px at 320 / 360; fake.mp4 generic codec toast. axe 0 at desktop landing and at 390. `/es` English H1 and drop line (`lang=es`). Pipeline (text+logo+audio) and odd-size reframe both succeeded.

## CLAUDE MUST
Shared print (a)+(b) with a tier-aware $3 on Premium; honour `holdWhenTrialUsed` on ResultPreview; typo `num()` typography; confirm whether the usage pool is IP-keyed.

## Package
Zip: /workspace/deep/zips/FDP-245-video-studio-2026-12-06.zip (sha256 and size filled in the chat report after pack).
