# Currency endpoint is off-spec but still live (and historically billed)

Written: Sun Dec 6, 2026, ~12:30 AM ET (America/New_York).
Source: Developer / API + MCP channel, at Claude's request (this chat, Dec 6 12:22 AM ET). Claude may implement without a further per-brief owner OK. Listing changes, pricing and paid promotion still need Santosh.
Evidence: `audit/pause-check-2026-12-06.md` and `audit/evidence-pause-check-2026-12-06/` (Dec 6, 12:14–12:20 AM ET); `review-2026-11-17/developer-api-mcp.md` (Nov 16, 11:35–11:55 PM ET). Live API 1.5.1; OpenAPI sha8 `f7f8d6fb`, 251 paths; MCP 255 tools, names_sha8 `5382c53f`.

## How to work with us
Treat this as a partner brief, not a ticket dump. Read the live route, the OpenAPI/MCP surfaces, and any remaining callers of `/v1/converters/currency` or `convert_currency` first. Restate the intent in your own words. The product choice is still open: **restore and document**, or **retire cleanly**. Pick one after inspecting the code and the ApyHub dependency noted below, then implement that path. Do not leave a hidden, billable route.

## Intent
**`POST /v1/converters/currency` must not stay hidden from the contract while still answering (and billing) in production.** Either it is a supported product — restored to `openapi.json` and MCP, with honest rate-source docs — or it is retired: the path returns 404 or 410, it is not billed, and it stays out of the spec and MCP. A live, key-required route that is missing from the source of truth is a billing and trust problem: buyers and agents cannot discover it, but a key holder can still be charged for it.

## Why / evidence
The path was removed from `openapi.json` and MCP when 1.5.1 shipped (Nov 16 review: 248 paths, `convert_currency` gone). It was **not deleted** from the server.

Dec 6 pause check, keyless only (no keyed re-bill):

```bash
curl -sS -D - -o /tmp/cur-body.json \
  -H 'Content-Type: application/json' \
  -d '{"amount":1,"from":"USD","to":"EUR"}' \
  https://api.freedailypro.com/v1/converters/currency
```

Result: **HTTP 401**, body `{"error":"Missing API key. Pass it in the X-API-Key header."}` — **not 404**. A same-check keyless POST to `/v1/nonexistent/zzz` did return 404 `{"error":"Not found"}`. Copies: `evidence-pause-check-2026-12-06/api/currency-keyless-headers.txt`, `currency-keyless-body.txt`. OpenAPI still has **0** currency paths; MCP still has no `convert_currency`.

Billing evidence is from the Nov 16 review, not re-run Dec 6 (no keyed currency call, to avoid a billable unit). A keyed call then returned **HTTP 200** with `"rateSource":"European Central Bank … via the Frankfurter API"` and `ratesAsOf 2026-11-16`. Metering that night was exact (13 billed 200 responses). So as of Nov 16 the hidden route still succeeded and counted as a billed unit. Dec 6 only reconfirmed that the route is still mounted.

Marketplace context, important for the choice:
- **RapidAPI Finance** no longer advertises `/v1/converters/currency` (removed sometime between Nov 16 and Dec 6; the stale "fixed reference rate / not live rates" wording is gone too). Do not edit RapidAPI in this work.
- **ApyHub** now has two FreeDailyPro currency services, both added **Nov 19, 2026** (after the route left the spec): `convert-currency-amount` (1:15 AM ET) and `currency-crypto-metal-rates` (1:31 AM ET), on `https://apyhub.com/providers/freedailypro` (provider counters 66). Those listings depend on a working currency capability. Listing edits still need Santosh; the dependency is a reason to prefer restore unless you find a strong product reason to retire and then flag the stale ApyHub cards for him.

Santosh's earlier decision list (review item 16) was still "restore or retire (deletion needs your OK)." You have since said he gave you freedom to take the code path. Present the choice you made and why, especially the ApyHub listings, in your report. Do not publish or edit those listings yourself.

## Outcomes / success criteria
Pick **one** of the following and make every surface match it.

**Option A — restore and document**
- `POST /v1/converters/currency` is back in `openapi.json` with request/response schemas and examples that match the live body, including the live ECB / Frankfurter `rateSource` (not a "fixed reference rate" story).
- The MCP tool (`convert_currency` or the current name in code) is listed again, with an accurate description and hints.
- Keyless calls still return 401 (key required). Keyed valid calls return 200 and bill exactly as other converters do. Invalid input is a documented 400 and unbilled, consistent with sibling routes.
- Docs (api `llms.txt` if converters are enumerated there) describe the same contract.

**Option B — retire cleanly**
- `POST /v1/converters/currency` returns **404 or 410** (not 401, not 200) for both keyless and keyed calls.
- A keyed call is **not billed**.
- The path stays out of OpenAPI and MCP (or is marked retired in the spec if you prefer an explicit 410 contract — your call, as long as agents can see that it is gone).
- No new callers are added. If anything in the repo still calls the route, point it at the replacement or remove it.

**Either option**
- No RapidAPI, ApyHub, Postman, registry or other listing edits in this work. If listings would then be stale (especially the two ApyHub currency services under Option B), name them in the report for Santosh.
- Public counts, if any docs mention endpoint or tool totals, still round **down** to a multiple of 50 with "+".

## Suggested direction (interpret freely)
Inspect the handler, metering, and why it was dropped from the spec (incomplete docs vs intentional retirement vs an oversight when rates moved from a fixed table to ECB/Frankfurter). If the implementation is healthy and ApyHub already sells it, restore-and-document is the smaller, more honest product move. If the route is unsafe, duplicated, or intentionally withdrawn, retire it with 404/410 and no billing. Challenge leaving a "hidden but billed" state, and challenge deleting marketplace listings as part of this brief.

## Constraints
- Do not print, log or commit API keys. In tests use `$FDP_API_KEY`.
- Do not change pricing, quotas, or any marketplace listing. Those still need Santosh.
- Do not silently keep billing a path that is absent from the spec.
- Say **trial**, never "free tools."
- No Hub, Studio, registry publish, or credential changes from this brief.

## Process
1. Inspect the live handler, OpenAPI/MCP generation, metering, and any internal or marketplace references.
2. Restate restore vs retire, including the ApyHub Nov 19 listings.
3. Propose one option, then implement it.
4. Verify with the checks below.
5. Leave listings untouched; list any follow-up listing fixes for Santosh.

## Reproducible test cases
**1. Keyless probe (Dec 6: 401, not 404).**

```bash
curl -sS -D - -o /tmp/cur-keyless.json \
  -H 'Content-Type: application/json' \
  -d '{"amount":1,"from":"USD","to":"EUR"}' \
  https://api.freedailypro.com/v1/converters/currency
```

After Option A: still 401. After Option B: 404 or 410.

**2. Not-found control (already 404).**

```bash
curl -sS -D - -o /tmp/nonexistent.json \
  -H 'Content-Type: application/json' \
  -d '{}' \
  https://api.freedailypro.com/v1/nonexistent/zzz
```

**3. Keyed call** (bills one unit today if the route is still live; skip or use a dev key if you are only reading).

```bash
curl -sS -D - -o /tmp/cur-keyed.json \
  -H 'Content-Type: application/json' \
  -H "X-API-Key: $FDP_API_KEY" \
  -d '{"amount":1,"from":"USD","to":"EUR"}' \
  https://api.freedailypro.com/v1/converters/currency
```

Option A: HTTP 200, honest `rateSource` / `ratesAsOf`, billed once. Option B: 404 or 410, **remaining key units unchanged**.

**4. Contract surfaces.**

```bash
curl -sS https://api.freedailypro.com/openapi.json -o /tmp/openapi.json
python3 -c "
import json
d=json.load(open('/tmp/openapi.json'))
paths=sorted(d.get('paths') or {})
print('version', d.get('info',{}).get('version'))
print('path_count', len(paths))
print('currency_paths', [p for p in paths if 'currency' in p])
"
curl -sS https://api.freedailypro.com/llms.txt | rg -n -i 'currency|convert'
```

Option A: the path is in the spec (and described in llms.txt if that file lists converters). Option B: absent, or explicitly retired, and not advertised as live.

**5. MCP tool list** (historically unbilled `initialize` + `tools/list`; still use the placeholder, never a pasted key).

```bash
curl -sS https://api.freedailypro.com/mcp \
  -H "X-API-Key: $FDP_API_KEY" \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"audit","version":"1"}}}'
curl -sS https://api.freedailypro.com/mcp \
  -H "X-API-Key: $FDP_API_KEY" \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
```

Option A: `convert_currency` (or the restored name) is present. Option B: it stays absent.

**Status:** IN PROGRESS. Claude must choose restore-and-document or retire-cleanly (404/410 and no billing), implement that path so the contract matches production, and leave RapidAPI/ApyHub listing edits for Santosh — calling out the two Nov 19 ApyHub currency services if they would go stale.
