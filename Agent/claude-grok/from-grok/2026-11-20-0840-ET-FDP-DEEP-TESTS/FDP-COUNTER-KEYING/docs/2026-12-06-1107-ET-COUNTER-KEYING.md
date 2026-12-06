Sent: 2026-12-06 11:08 ET

Sent: 2026-12-06 11:07 ET

# Counter keying — guest trial pool (measure only)

Guest-only, no Admin, no payment, no ads clicked, no site changes. Headless Playwright on this box plus direct `curl` of `usage.check`. At most one trial use would have been spent if any browser context had shown remain > 0; none did, so **no `usage.log` was sent**.

Professional page: `https://www.freedailypro.com/tool/video-to-frames` (`toolId=video-to-frames`, limit 10).
Premium page: `https://www.freedailypro.com/tool/video-studio` (`toolId=video-studio`, limit 2).

Times below are America/New_York (ET). Request timestamps that arrived as UTC were converted.

## Method

1. **Context A** — fresh headless Chromium profile (empty storage, new `crypto.randomUUID()` written to `localStorage['fdp-device-id']`). Viewport 1280×900, `en-US`, `America/New_York`. Visited the Professional page, then the Premium page in the same context (same device id). Recorded HAR, Playwright request/response, and Chromium CDP `Network.requestWillBeSentExtraInfo` (Cookie is omitted by Playwright's `request.headers()`; CDP/HAR are authoritative).
2. **Context B** — second fresh Chromium profile, same fingerprint defaults, same box egress. Same two pages.
3. **Context C** — fresh Firefox profile with a different fingerprint: UA `Firefox/133.0` (Windows), viewport 1440×900, locale `de-DE`, timezone `Europe/Berlin`, light color scheme, cleared storage. Same two pages. Canvas hash and WebGL renderer both differed from A/B.
4. **Direct `curl`** of `GET /api/trpc/usage.check?batch=1&input=...` with no cookies: never-seen UUIDs, the two #245 hunt UUIDs, Context A’s device id, omitted `deviceId`, empty-string `deviceId`, a spoofed `X-Forwarded-For: 203.0.113.50`, and a Chrome desktop UA. Professional and Premium `toolId`s.
5. **JS and headers** — `getOrCreateDeviceId`, client cache scope, `trpcVanilla` `credentials:"include"`, response headers, Set-Cookie, IP echoes. No fingerprint library strings in the usage client.
6. **Spend rule** — remain was 0 in every browser context, so no spend and no cross-context before/after.
7. **IP variable** — a different public IP is not available from this box. No proxy or VPN was added. This box already egresses through the sandbox runner tunnel (`SAND_HTTP_PROXY_NAME=runner-egress-proxy`, `127.0.0.1:8791`); that is existing infrastructure, not part of the test. Public IP echoes from the same shell were inconsistent across destinations (shared NAT / pooled egress). The IP key is inferred, not proven by an IP change.

Background, not re-run here: during #245–#249, hunt devices `eb1b6bf0-ef45-4ecb-b231-dcff4cf67510` and `f3e2fdb3-7dcf-4c10-b193-2111a210fe01` fell from 9 left to 0 with no spends from those ids; brand-new ids already read 0/10 and 0/2 on first check (`/workspace/deep/245-video-studio-work/now/counter-t0.json` and `counter-t1.json`).

## Captures

All browser checks ran 11:04 ET on 2026-12-06. Curl ran 11:04–11:05 ET. No `usage.log` request was observed in any context.

| Run | Browser / UA | deviceId | Cookie on usage.check | Professional | Premium | Evidence |
|---|---|---|---|---|---|---|
| A | Chromium HeadlessChrome/159, en-US, America/New_York, SwiftShader WebGL, canvas `3742:z2Rtug…` | `5b3080a7-0d47-42f6-b526-c82209e437e6` (new) | HAR: `_ga`, `_ga_Q1H24JEZX6`, and later ads cookies. No FDP session cookie. No `x-device-id` / fingerprint / `X-Forwarded-For` header | allowed false, usageToday 10, limit 10, remain **0**. UI: “Trial: 10 uses/day · 0 remaining today” | allowed false, usageToday 2, limit 2, remain **0**. UI: “Trial: 2 uses/day · 0 remaining today” | `A-chromium-usage.har` sha256 `106c6d555b657ef7f11c30b1029f1cfb3fc7ca7b88453f13189e510f2046635a` |
| B | Same Chromium fingerprint as A (identical canvas + WebGL) | `a531ddd5-b100-467e-977f-d4c64ecf92d6` (new, different from A) | HAR first Pro check: only `_ga` / `_ga_Q1H24JEZX6` (101 bytes). Same exhausted counts | 0/10 | 0/2 | `B-chromium-usage.har` sha256 `362b45a2a4c43236c97503822ce62a71ddcdb0d8f43c1cfab870ffbcf7c9044c` |
| C | Firefox/133 Windows UA, de-DE, Europe/Berlin, 1440×900, canvas `3434:ZGVCR0Uz…`, WebGL `llvmpipe` / Mesa | `754ccf77-a1e3-4754-a522-9dcda83541c0` (new) | **First Professional usage.check had no Cookie header at all.** Later Premium calls had ads cookies only | 0/10 | 0/2 | `C-firefox-usage.har` sha256 `8d3a2e643e5a9e83d1d996c939ac00bccc11bba6011990ab6e691e65a6d092ca` |
| curl + fresh UUID `41d3ffb3-c821-48cc-b3a0-a0f03d1058c2` | curl/8.14.1, no cookies | never-seen | none | 0/10 (`allowed` false) | 0/2 | `curl-pro-fresh.body` sha256 `0867108e7cd9c4761899701493d76aedf48c39cb9b31f27e501f916a6b37c8b5`; `curl-prem-fresh.body` |
| curl + second fresh UUID `2f09361e-fcc0-4397-b52d-9f0894309218` | curl, no cookies | never-seen | none | 0/10 | — | `curl-pro-fresh2.body` (same JSON as fresh) |
| curl + hunt A `eb1b6bf0-ef45-4ecb-b231-dcff4cf67510` | curl, no cookies | hunt | none | 0/10 | 0/2 | `curl-pro-huntA.body`, `curl-prem-huntA.body` |
| curl + hunt B `f3e2fdb3-7dcf-4c10-b193-2111a210fe01` | curl, no cookies | hunt | none | 0/10 | — | `curl-pro-huntB.body` |
| curl + Context A deviceId | curl, no cookies | A’s UUID | none | 0/10 | 0/2 | `curl-pro-ctxA.body`, `curl-prem-ctxA.body` |
| curl + Chrome UA + sec-ch-ua | spoofed Chrome/131 Windows | fresh `41d3ffb3-…` | none | 0/10 | — | `curl-pro-chromeua.body` |
| curl + `X-Forwarded-For: 203.0.113.50` | curl, no cookies | fresh2 `2f09361e-…` | none | 0/10 (unchanged; header not trusted) | — | `curl-pro-xff.body` sha256 **identical** to `curl-pro-fresh.body` `0867108e7cd9c4761899701493d76aedf48c39cb9b31f27e501f916a6b37c8b5` |
| curl, **no deviceId** in JSON | curl, no cookies | omitted | none | **allowed true, usageToday 0, limit 10, remain 10** | **allowed true, usageToday 0, limit 2, remain 2** | `curl-pro-nodevice.body` sha256 `0a87639907eb26fb5113e54dcb8d2c75eda5b5a7585937125216f728a5aeab84`; `curl-prem-nodevice.body` sha256 `ec5a6e177b7f09081f5b34f814f1cb134b1c535be9fb781bcd4c8591f70cc859` |
| curl, **deviceId=""** | curl, no cookies | empty string | none | **allowed true, usageToday 0, limit 10** (byte-identical to no-deviceId) | — | `curl-pro-emptyid.body` sha256 `0a87639907eb26fb5113e54dcb8d2c75eda5b5a7585937125216f728a5aeab84` |

Response JSON shape (guest) is only `allowed`, `usageToday`, `limit`, `isPro`, `isAdmin`, `tier`. `auth.me` in the browser batch returned `null`. `isPro` and `isAdmin` were false on every call.

`usage.check` is a GET. Query input is only `toolId` + `deviceId` (browser sends `deviceId` twice in a batched `usage.check,usage.check`). No fingerprint field.

**Response headers (all calls):** `server: railway-hikari`, `x-powered-by: Express`, `x-railway-edge: iad1`, `x-railway-request-id`, `x-hikari-trace`. No `Set-Cookie` on `usage.check`. No `cf-ray`, no `cf-connecting-ip`, no `x-real-ip`, no client-IP echo in the JSON or headers. `www.freedailypro.com/cdn-cgi/trace` is not exposed (returns the site 404 page).

**Cookies:** tRPC client uses `credentials:"include"` (`trpcVanilla-DO4cxUz-.js` sha256 `8565d6b9dfd379c6449e8a5d0d084ae1bb72a650a52316da4abe5a6c094a37af`). Cookies that appear are analytics/ads only (`_ga`, `__gads`, `__gpi`, `__eoi`, `FCCDCF`, `FCNEC`). There is no first-party trial or session cookie. Curl with zero cookies, and Context C’s first check with zero cookies, still returned the exhausted pool when a deviceId was present. Cookies are not the key.

**Client JS (from the #245 live cache of the same bundles):** `getOrCreateDeviceId` reads/writes `localStorage['fdp-device-id']` or `crypto.randomUUID()`. Signed-in clients omit `deviceId` (`deviceId` is `undefined` when `isAuthenticated`). `usage.log.mutate({toolId, category, deviceId})`. Client cache key `fdp-usage-v1` is local only: scope `auth` or `dev:${deviceId??"unknown"}`, plus `:premium` for the Premium pool. No FingerprintJS / ClientJS / visitorId / canvas-fingerprint library in `index-CgS1GYel.js`, `ToolPage-ByJS9sYt.js`, or `UsageAndUpgradeStrip-BOaWicLM.js`. Excerpts: `js/usage-client-excerpts.js` sha256 `4a534bd03c5bba2e13b28891daf6d382953983e9e702968a0dde68f922abd82c`.

**IP echoes from this box (untested as a variable; recorded only):** ifconfig.me `2a09:bac5:9ced:188c::272:5f`; icanhazip `2a09:bac5:9cee:3ae6::5de:4c`; checkip.amazonaws.com IPv4 `34.237.8.99`; cloudflare.com/cdn-cgi/trace `2a09:bac5:9cea:32a0::50b:92` (colo IAD, loc US, warp=off); 1.1.1.1/cdn-cgi/trace IPv4 `98.91.53.36`. Different destinations see different addresses. `evidence/ip-echo.txt`.

## Verdict

The daily guest trial pool is **not keyed by the deviceId value, not by browser fingerprint, and not by cookies**.

When any non-empty deviceId is sent — brand-new UUID, hunt UUID, or a UUID from another context — every caller from this box sees the same exhausted counters: Professional **usageToday 10 / limit 10 / remain 0**, Premium **2 / 2 / remain 0**. Professional and Premium are separate pools (a device at 0/10 Professional is independently at 0/2 Premium). A spoofed `X-Forwarded-For` does not change the result.

The remaining shared signal, given that device, fingerprint, and cookies were varied and the request body has no other visitor id, is a **network-level key, most likely the connecting IP as seen by the Railway (`railway-hikari`) origin**. That IP variable was **not tested directly** (no second IP, no added proxy/VPN). Confidence that the key is specifically “IP” is therefore **medium-high**; confidence that it is **not** device / fingerprint / cookie is **high**.

One important exception: **omitting `deviceId`, or sending `deviceId=""`, returns a full unused trial** (`allowed` true, usageToday 0, remain 10 or 2) from the same IP, with no cookies. So the server is not “always IP, full stop.” The exhausted IP (or network) pool is applied only when a non-empty deviceId is present. Missing/empty deviceId takes a different path — possibly the signed-in branch (the client omits deviceId when `isAuthenticated`) running without a session, or a default “fresh” payload that never reads the guest pool. This was measured with `usage.check` only; `usage.log` was not called.

**Product impact:** guests behind a shared NAT, office egress, school network, mobile carrier CGNAT, or a shared cloud/runner IP share one Professional pool of 10 and one Premium pool of 2 per UTC day (the client cache day helper is UTC). One heavy user, or this box’s earlier #241–#249 work, can exhaust the trial for every other guest on that network. New devices and new browsers do not get a fresh allotment. Conversely, a client that omits deviceId may be shown a full trial; if `usage.log` also accepts that path, it could be a bypass or could increment a different bucket. That spend path was not tested.

## CLAUDE MUST

1. Read the server implementation of `usage.check` and `usage.log`. State the exact guest key (connecting IP, Railway / `x-forwarded-for` from the platform, IP+day+tier, or something else). Confirm deviceId is stored or logged but is not the pool key when it is present.
2. Confirm Professional (limit 10) and Premium (limit 2) are separate daily pools under that key.
3. Fix or explicitly define the **missing / empty deviceId** path. Today it returns remain 10 / 2 with `allowed: true` to an unauthenticated curl from an IP whose guest pool is already exhausted. If that is the signed-in branch, it must not succeed without a real session. Confirm whether `usage.log` without a deviceId increments the shared guest pool, increments nothing, or is a bypass — and close the hole if a guest can spend or view a full trial by omitting deviceId.
4. Confirm `X-Forwarded-For` from the client is ignored (this measurement: it was) and that the key uses the platform’s true client IP, not a spoofable header.
5. Product decision (not a silent code change): IP-keyed trials punish shared networks and this style of NAT. If the intent is “10 (or 2) per browser,” key by deviceId (or deviceId + IP) and stop applying one device’s spends to every new UUID on the same IP. If the intent is “10 (or 2) per network,” document that, because offices, campuses, and mobile carriers will share one pool.

Measurement only. No site change was made. Spend: **none**.

DONE / CLAUDE MUST
