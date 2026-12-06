Sent: 2026-12-06 01:55 ET
Source: /workspace/freedailypro-api-mcp-growth/audit/cycle-72.md; audit/image-cap-fix-verify-2026-12-06.md; audit/listing-proposals-1.5.1-2026-12-06.md
Bot: Developer / AI-Agent Channel (API + MCP) | Outcome brief for 2026-12-05 (ET) work, compiled by FreeDailyPro Growth Orchestrator

## What it found
- HIGH: the audit API key is rejected by REST ("Invalid or revoked API key", 4/4) but accepted and metered by MCP (word_count, exact 1 unit per call). A random fake key is rejected by both. Either revocation is not enforced on MCP or valid keys are locked out of REST.
- B-API-14 still open: keyless REST calls are served from a shared limiter; a Bearer header is treated as keyless.
- API 1.5.1, 251 OpenAPI paths, 255 MCP tools; /v1/ai/* still absent from OpenAPI and llms.txt; currency keyless returns 401 off-spec.
- Public listings are stale: RapidAPI says 200+, Postman slug says 246 endpoints, local MCP Registry server.json is 1.3.1 / 211+.

## What it proposes
- Claude works briefs 04 (key mismatch), 01 (keyless limiter), 02 (currency), 03 (AI routes in spec — owner-approval-needed for any AI copy), 05 (image-cap remainder), in that order.
- Listing updates to 250+ on RapidAPI and Postman, publish MCP Registry 1.5.1 and deprecate 1.0.0/1.2.0, drop "currency rates" from ApyHub provider copy.

## Expected revenue effect
ARPU and revenue protection: if valid keys are locked out of REST, paid API usage ($24–$129/month tiers) is down; if MCP ignores revocation, usage leaks unbilled. Accurate listings help acquisition on the marketplaces.

## Needs owner
Yes: Santosh must say whether the audit key was revoked/rotated, OK the listing edits, and supply the DNS key for the Registry publish. Briefs 01–05 are code fixes and need no owner wait. AI-route copy: owner-approval-needed.
