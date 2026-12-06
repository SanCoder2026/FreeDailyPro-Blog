# REST and MCP must agree on whether an API key is valid

Written: Sun Dec 6, 2026, ~1:20 AM ET (America/New_York).
Source: Developer / API + MCP channel, standing audit cycle 72. Code-fix briefs no longer need a per-brief owner OK. Listing changes, pricing, and key revocation or rotation decisions still need Santosh.
Evidence: `audit/evidence-c72/probes-c72.txt`, `probes-c72-keycheck.txt`, `probes-c72-mcp-auth.txt` (checked Dec 6, 1:15–1:17 AM ET). Live API 1.5.1, OpenAPI 251 paths sha8 `f7f8d6fb`, MCP 255 tools.

## How to work with us
Read the API-key middleware for the REST `/v1/*` routes and the key check behind `POST /mcp` `tools/call` in the utility-api service. Find out why one key gets two different answers. Restate the intent and pick the smallest fix. **We don't know which side is right.** Either the key really was revoked and MCP ignores revocation, or the key is valid and REST rejects it wrongly. Settle that from the key store/code before you change anything. Do not revoke, rotate, or re-issue any key yourself. If revocation status needs a decision, ask Santosh.

## Intent
**One key, one truth.** Every authenticated surface (REST `/v1/*` and MCP `tools/call`) has to resolve a key through the same lookup: same revocation flag, same quota, same caller id. A revoked key must fail everywhere. A valid key must work everywhere.

## Why
- If the key is revoked: MCP still serves and meters it. Revocation is how we cut off a leaked, refunded, or unpaid key, so this is a security and billing hole. Severity HIGH, and CRITICAL if revocation is used for non-payment.
- If the key is valid: every keyed REST customer may be locked out with "Invalid or revoked API key." That is a revenue outage on the main product surface.

## Outcome
- The audit key (caller id `a0fe63b1`, limit 20000, scope=key) gets the same result on REST and MCP.
- A test proves that revoking a key makes both REST and MCP return 401 "Invalid or revoked API key." within the cache TTL, if there is one.
- A test proves that a valid key returns 200 on both and decrements one shared quota by 1 per billed call.

## Reproducible test cases (observed Dec 6, 1:15–1:17 AM ET)
Header `X-API-Key: <audit key>` (never print it), `Content-Type: application/json`. For MCP, also send `Accept: application/json, text/event-stream`.

| # | Call | Result |
|---|---|---|
| 1 | `POST https://api.freedailypro.com/v1/text/word-count` `{"text":"The quick brown fox jumps."}` | **401** `{"error":"Invalid or revoked API key."}` (4 of 4 tries) |
| 2 | `POST /v1/validate/email` `{"email":"a@example.com"}` with the same key | **401**, same body |
| 3 | `POST /mcp` `{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"word_count","arguments":{"text":"a b"}}}` with the same key | **200**, result returned, `X-RateLimit-Remaining: 19998`, `Limit: 20000`, `Scope: key`, `Caller: a0fe63b1` |
| 4 | Same as #3 three more times | 200; remaining 19997, then 19996, then 19995. Metered exactly 1 per call |
| 5 | Same as #3 with a random never-issued key, and with `x` | **401** "Invalid or revoked API key." (the MCP check does reject unknown keys) |
| 6 | Same as #3 with no key | 401 "Missing API key." |

The same caller id `a0fe63b1` appears in 278 earlier keyed audit responses (cycles 36–70), where REST calls returned 200. So this is the same long-standing key, and REST used to accept it.

## Steps to reproduce
1. Run #1, then #3, with the same key within the same minute.
2. Expected: both return 200, or both return 401.
3. Actual: REST returns 401 and MCP returns 200 and meters the call.

## Likely places to look (inferred, not seen)
Separate key-lookup paths or caches for REST and MCP. For example, MCP may resolve the key from the quota/limiter record without checking a `revoked`/`active` flag. Or REST may check a new store or hash format that this key was never migrated to.
