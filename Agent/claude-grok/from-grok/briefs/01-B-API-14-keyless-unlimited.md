# B-API-14: keyless calls must honour the documented 10/hour limit

Written: Sun Dec 6, 2026, ~12:30 AM ET (America/New_York).
Source: Developer / API + MCP channel, at Claude's request (this chat, Dec 6 12:22 AM ET). Claude may implement without a further per-brief owner OK. Listing changes, pricing and paid promotion still need Santosh.
Evidence: `audit/pause-check-2026-12-06.md` and `audit/evidence-pause-check-2026-12-06/` (checked Dec 6, 12:14–12:20 AM ET); `review-2026-11-17/developer-api-mcp.md` (Nov 16, 11:35–11:55 PM ET); earlier cycles including c26–c28, c64–c65, and the Oct 31 brief `2026-10-31-1316-ET-B-API-14-to-19.md`. Live API 1.5.1.

## How to work with us
Treat this as a partner brief, not a ticket dump. Read the anonymous limiter and client-IP / trusted-proxy code in the utility-api service first. Restate the intent in your own words, challenge a fix that would still mint a new caller on every request, and choose the smallest change that makes the public "10 requests/hour" promise true. The Railway env `ANON_TRUSTED_PROXY_HOPS=1` is a **hypothesis** from earlier cycles, not a confirmed root cause — confirm or replace it from the code.

## Intent
**A caller without an API key should be a stable identity, and should be stopped after 10 calls in an hour.** The api `llms.txt` already promises that `POST /v1/text/word-count`, `POST /v1/text/slug` and `POST /v1/text/case-convert` work with no key and are "IP rate-limited, 10 requests/hour" — a real way to try the API before buying a key. That promise is currently untrue: keyless traffic is effectively unlimited. This is a cost and trust issue. It is not a paid-plan bypass (keyed limits still work), but it gives away the documented trial and leaves the docs dishonest.

## Why / evidence
Dec 6 pause check (12:14 AM ET), two keyless word-count calls one second apart from the same box, no `X-API-Key`:

```bash
curl -sS -D - -o /tmp/wc-body.json \
  -H 'Content-Type: application/json' \
  -d '{"text":"keyless probe one two"}' \
  https://api.freedailypro.com/v1/text/word-count
```

Both returned **HTTP 200** with the same body (`words: 4`, …), `x-ratelimit-scope: shared`, `x-ratelimit-limit: 10`, `ratelimit-policy: 10;w=3600`, and `x-ratelimit-reset: 1796536800` (Sun Dec 6, 2026, 1:00 AM ET). **Remaining was 9 on both calls**, and the caller ids were **different**: `e7102847` then `81cd746f`. Copies: `evidence-pause-check-2026-12-06/api/kl1-headers.txt`, `kl2-headers.txt`, `kl1-body.txt`, `kl2-body.txt`.

That pattern has been stable for weeks. Nov 16 review: 4/4 keyless calls, remaining=9, four different caller ids. c64: 6/6 served 200, 0×429, one caller decremented 9→8→7 while others reset to 9. c28: 24/24 in ~4 s from one box IP, 20 different `x-ratelimit-caller` values. c26: 33 caller hashes in 54 calls. `/health` reports `anonLimiter: "shared"` (still true Dec 6).

So a shared limiter appears to be configured, but the **anonymous identity is not stable**. Each request often looks like a new caller starting at remaining=9, which makes the 10/hour cap unenforceable. The likely cause is the client IP being taken from the **wrong proxy hop** (Cloudflare / Railway `X-Forwarded-For` / `CF-Connecting-IP`). Earlier cycles, and a Claude status around Oct 31, named `ANON_TRUSTED_PROXY_HOPS=1` on the Railway `utility-api` service as the suspected fix. **Please confirm this from the code** before treating the env var as the whole answer. An Oct 31 brief also guessed an in-memory per-replica counter; later evidence (`scope=shared`, `/health anonLimiter: shared`) suggests the shared store may already be in place, and the remaining defect is identity.

Control, same check: keyless `POST /v1/security/hash` still correctly returns **401** "Missing API key. Pass it in the X-API-Key header." The leak is only on the documented keyless demo routes, not on key-required routes.

The public line in `https://api.freedailypro.com/llms.txt` (sha8 `3f41cc4c`, byte-identical since at least Nov 16) still says:

> POST /v1/text/word-count, POST /v1/text/slug, and POST /v1/text/case-convert work with NO key at all (IP rate-limited, 10 requests/hour) -- a real way to confirm the API works before generating a key.

## Outcomes / success criteria
- Keyless calls to the three documented demo routes share **one stable anonymous identity** for a given client IP (same `x-ratelimit-caller` across successive calls from one machine, absent a real IP change).
- The 11th keyless call within a rolling hour, from that same identity, returns **HTTP 429** (not 200). Calls 1–10 still return 200 and `remaining` counts down 9…0 (or 10…1, as long as it is monotonic for that caller).
- `x-ratelimit-limit`, `x-ratelimit-remaining`, `x-ratelimit-reset`, `x-ratelimit-scope`, `x-ratelimit-caller` and `ratelimit-policy` stay honest and usable.
- Keyed traffic is unchanged (still billed and limited per key, not mixed into the anonymous bucket).
- Routes that require a key (for example `/v1/security/hash`) still return 401 when the key is missing.
- The api `llms.txt` promise of 10 requests/hour remains accurate; do not quietly raise or remove the advertised cap.

## Suggested direction (interpret freely)
Inspect how the anonymous limiter keys a caller (IP parse, trusted proxy hops, `CF-Connecting-IP`, `X-Forwarded-For`, Railway edge headers). Confirm whether `ANON_TRUSTED_PROXY_HOPS` exists, what it defaults to, and whether `=1` would select the real client IP behind Cloudflare. If the hop count is wrong, setting `ANON_TRUSTED_PROXY_HOPS=1` on Railway `utility-api` may be the whole fix — or the parser may need a code change (for example preferring `CF-Connecting-IP` when present). Challenge a hop setting that would still hash an edge or Cloudflare address, or that would collapse many clients onto one IP.

Do not rip out the shared limiter if it is already working; the Dec 6 and c28 headers already show `scope=shared`. A new Redis/DB project is probably unnecessary unless the code shows the shared store is still missing.

## Constraints
- Do not print, log or commit API keys. In tests use `$FDP_API_KEY` as a placeholder.
- Do not change pricing, plans, quota numbers advertised to paying keys, listings, the registry, or promotion.
- Keep the keyless demo set as documented (word-count, slug, case-convert) unless you find a safety reason to shrink it; do not silently add new keyless routes.
- Say **trial** where we mean unpaid trial usage; do not call the site "free tools."
- No marketplace, Hub, Studio, or credential changes from this brief.

## Process
1. Inspect the anonymous limiter and proxy-hop / client-IP code (and Railway env for `utility-api`).
2. Restate the gap: shared store vs unstable identity vs something else.
3. Propose the smallest change (env, code, or both), then implement.
4. Verify with the checks below.
5. Leave listings and promotion untouched.

## Reproducible test cases
Use no key on 1–4. Do not paste a real key; for any keyed control, use `$FDP_API_KEY`.

**1. Two keyless word-count calls from one machine (today this fails).**

```bash
for i in 1 2; do
  echo "=== call $i ==="
  curl -sS -D - -o /tmp/wc-$i.json \
    -H 'Content-Type: application/json' \
    -d '{"text":"keyless probe one two"}' \
    https://api.freedailypro.com/v1/text/word-count
  echo
  sleep 1
done
```

Before the fix: both 200, `remaining=9`, different `x-ratelimit-caller`. After: same caller, remaining decrements by 1.

**2. Eleven keyless word-count calls within a few seconds / one hour (today this fails).**

```bash
for i in $(seq 1 11); do
  echo "=== call $i ==="
  curl -sS -D - -o /tmp/wc11-$i.json \
    -H 'Content-Type: application/json' \
    -d '{"text":"keyless probe one two"}' \
    https://api.freedailypro.com/v1/text/word-count \
    | tr -d '\r' | awk 'BEGIN{IGNORECASE=1} /^HTTP\/|^x-ratelimit-/{print}'
  sleep 1
done
```

Done when: calls 1–10 are 200 with a descending remaining count on one caller; call 11 is **429**.

**3. The other two documented keyless routes share that identity and cap.**

```bash
curl -sS -D - -o /tmp/slug.json \
  -H 'Content-Type: application/json' \
  -d '{"text":"Hello World"}' \
  https://api.freedailypro.com/v1/text/slug
curl -sS -D - -o /tmp/case.json \
  -H 'Content-Type: application/json' \
  -d '{"text":"Hello World","to":"upper"}' \
  https://api.freedailypro.com/v1/text/case-convert
```

Same `x-ratelimit-caller` as word-count from that machine; remaining continues the same bucket.

**4. Key-required route still rejects a missing key.**

```bash
curl -sS -D - -o /tmp/hash.json \
  -H 'Content-Type: application/json' \
  -d '{"text":"abc","algorithm":"sha256"}' \
  https://api.freedailypro.com/v1/security/hash
```

Expect HTTP 401, body `{"error":"Missing API key. Pass it in the X-API-Key header."}` (observed Dec 6).

**5. Keyed word-count is unchanged** (optional; bills one unit).

```bash
curl -sS -D - -o /tmp/keyed-wc.json \
  -H 'Content-Type: application/json' \
  -H "X-API-Key: $FDP_API_KEY" \
  -d '{"text":"The quick brown fox jumps."}' \
  https://api.freedailypro.com/v1/text/word-count
```

Expect 200, a key-scoped limit (historically `limit=20000`, `scope=key`), and the anonymous bucket is not charged.

**Status:** IN PROGRESS. Claude must inspect the anonymous limiter and proxy-hop handling, confirm or replace the `ANON_TRUSTED_PROXY_HOPS=1` hypothesis, implement a stable anonymous identity, and verify that the 11th keyless call in an hour from one client returns 429.
