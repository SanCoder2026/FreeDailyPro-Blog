# Document the 12 `/v1/ai` routes and fix their MCP hints

Written: Sun Dec 6, 2026, ~12:30 AM ET (America/New_York).
Source: Developer / API + MCP channel, at Claude's request (this chat, Dec 6 12:22 AM ET). Claude may implement without a further per-brief owner OK. Listing changes, pricing and paid promotion still need Santosh.
Evidence: `audit/pause-check-2026-12-06.md` and `audit/evidence-pause-check-2026-12-06/` (Dec 6, 12:14–12:20 AM ET); `review-2026-11-17/developer-api-mcp.md` (Nov 16, 11:35–11:55 PM ET). Live API 1.5.1; OpenAPI sha8 `f7f8d6fb`, 251 paths, **0** `/v1/ai/*` entries; MCP 255 tools, names_sha8 `5382c53f`, **12** `ai_*` tools. api `llms.txt` sha8 `3f41cc4c` (byte-identical to Nov 16, 0 AI mentions). Site `llms.txt` sha8 `62244dad` (adds AI Newsletter Writer).

Earlier notes said **11** AI routes and tools. That count is stale. As of Dec 6 there are **12**, including the new `POST /v1/ai/newsletter-draft` / `ai_newsletter_draft`. Please use 12 everywhere in this work.

## How to work with us
Treat this as a partner brief, not a ticket dump. Read the live `/v1/ai/*` handlers, how OpenAPI and the api `llms.txt` are generated, the MCP tool annotations, `/developers`, and both `llms.txt` files first. Restate the intent in your own words, challenge a docs-only change that would leave `ai_video_make` marked read-only, and choose the smallest change that makes the contract match what is already live. `/developers` already calls `openapi.json` "the source of truth"; it is not one for these routes today.

## Intent
**The live AI API should be a first-class, documented product.** All 12 `/v1/ai/*` routes belong in `openapi.json` with schemas and examples, the api `llms.txt` should have an AI section, and the MCP hints must tell the truth: these tools call external AI providers (`openWorldHint` true), and generating or costly tools are not read-only, and are idempotent only where that is actually true. Agents that trust the spec currently cannot see a surface that `/developers` and the site `llms.txt` already advertise, and a client that honours hints can treat a paid video job as safe to repeat.

## Why / evidence
`/developers` and the DevelopersPage bundle list these 12 REST routes and matching MCP tools:

| Site name | REST | MCP |
|---|---|---|
| AI Document Q&A | `POST /v1/ai/chat-documents` | `ai_document_qa` |
| AI Invoice Extractor | `POST /v1/ai/document-extract` | `ai_invoice_extract` |
| AI PDF Redactor | `POST /v1/ai/pii-redact` | `ai_pdf_redact` |
| AI Presentation Maker | `POST /v1/ai/presentation` | `ai_presentation_make` |
| AI Prompt Optimizer | `POST /v1/ai/prompt-optimize` | `ai_prompt_optimize` |
| AI Token Trimmer | `POST /v1/ai/token-trim` | `ai_token_trim` |
| AI Content Repurposer | `POST /v1/ai/repurpose` | `ai_content_repurpose` |
| AI Video Script Writer | `POST /v1/ai/video-script` | `ai_video_script` |
| AI Video Maker | `POST /v1/ai/video-jobs` | `ai_video_make` |
| AI Audio Transcriber | `POST /v1/ai/transcribe` | `ai_audio_transcribe` |
| AI Social Publisher | `POST /v1/ai/social-package` | `ai_social_package` |
| AI Newsletter Writer | `POST /v1/ai/newsletter-draft` | `ai_newsletter_draft` |

The last row is new since the Nov 16 review (11 tools). The site `llms.txt` changed only by adding AI Newsletter Writer at `/tool/ai-newsletter-writer`. The routes are live: keyless POSTs to `/v1/ai/chat-documents`, `/v1/ai/token-trim` and `/v1/ai/newsletter-draft` each returned **401** "Missing API key. Pass it in the X-API-Key header." (not 404) on Dec 6.

They are still missing from the contract:
- `openapi.json` has **0** paths under `/v1/ai/`.
- api `llms.txt` has **0** AI mentions (still sha8 `3f41cc4c`).
- No `ai` toolset was observed in this check (`list_toolsets` on Nov 16 had 24 toolsets and no `ai`).

MCP annotations on **all 12** `ai_*` tools, including the new `ai_newsletter_draft`, are:

`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false`

That includes `ai_video_make`, a side-effecting, credit-consuming job, marked read-only and safe to repeat. Copy: `evidence-pause-check-2026-12-06/api/ai-tools-hints.txt`. The Nov 16 review also noted that 401/402/409 (`CONFIRM_REQUIRED`, `X-FDP-Confirm: 1`) and allowance responses are undocumented. Please inspect the live error and confirmation shapes and document what is real; do not invent status codes.

Public count rule (standing, Santosh): display counts rounded **down** to a multiple of 50 with "+". MCP is now 255 tools (253 real + 2 discovery helpers). Public wording should be **250+**, not 200+ and not 255.

## Outcomes / success criteria
- All **12** `/v1/ai/*` routes are in `openapi.json` with request and response schemas and examples that match the live handlers. Document the real auth and error contract (at least 401 missing key; plus 402/409/allowance/`X-FDP-Confirm` where those actually exist).
- The api `llms.txt` has an AI section that names the 12 routes (and their MCP tools is fine) so an agent can discover them from that file alone.
- MCP hints are correct: `openWorldHint: true` on these tools because they call external AI providers. Generating or costly tools (including `ai_video_make`, and any other job that creates an asset or spends credits) have `readOnlyHint: false`. `idempotentHint` is true only where a repeat is actually safe and has the same effect; `ai_video_make` is not idempotent if a repeat starts another paid job.
- Site `/developers` and the site `llms.txt` stay consistent with the spec (they already list the 12). If you add an `ai` toolset (`/mcp/ai`), that is welcome but not required if you have a better way to make the tools discoverable.
- Public counts on any surface you touch: 255 MCP tools shows as **250+**. Do not write exact figures like 255 or 251 in public copy.
- No marketplace listing, pricing, or paid-promotion changes in this work.

## Suggested direction (interpret freely)
Follow the same OpenAPI and llms generation path used for Speech or Validation, if those are already in the spec. Fix annotations at the shared default if AI tools inherit `openWorldHint: false` / `readOnlyHint: true` as a group default — a per-tool special case only on `ai_video_make` would leave the other generating tools wrong. Challenge marking a provider-backed tool as closed-world, and challenge documenting routes without examples. A keyed live generate is not required to finish the docs if you can read handlers and existing `/developers` copy; avoid spending AI-weighted units just to write the spec.

## Constraints
- Do not print, log or commit API keys. In tests use `$FDP_API_KEY`.
- Do not change AI pricing, allowances, or plan copy unless a docs line is already wrong vs the live behaviour — and do not invent a new paid tier.
- Do not edit RapidAPI, ApyHub, Postman, the official MCP Registry, Glama, or other listings. Those still need Santosh.
- Name providers in the spec only if the product already discloses them; the separate "name the AI providers in the consent line and Privacy Policy" item is out of scope here unless you are already in that copy.
- Say **trial**, never "free tools." The api `llms.txt` still says "the **free** tools list_toolsets and search_tools"; if you touch that file, prefer unbilled wording such as "costs no calls," but do not expand this brief into a full wording sweep.
- Public counts round down to a multiple of 50 with "+".
- No Hub, Studio, or credential changes from this brief.

## Process
1. Inspect the 12 handlers, OpenAPI/llms generation, MCP annotation defaults, `/developers`, and both `llms.txt` files.
2. Restate what is live vs what the contract says, including the 12th newsletter route and the hint defaults.
3. Propose schemas, the llms section, and the hint matrix (especially which tools are not read-only or not idempotent), then implement.
4. Verify with the checks below. Prefer contract and keyless 401 checks over paid AI generations.
5. Leave listings and pricing untouched.

## Reproducible test cases
**1. The 12 routes are live (keyless 401, not 404) and still absent from the spec today.**

```bash
for path in \
  /v1/ai/chat-documents \
  /v1/ai/document-extract \
  /v1/ai/pii-redact \
  /v1/ai/presentation \
  /v1/ai/prompt-optimize \
  /v1/ai/token-trim \
  /v1/ai/repurpose \
  /v1/ai/video-script \
  /v1/ai/video-jobs \
  /v1/ai/transcribe \
  /v1/ai/social-package \
  /v1/ai/newsletter-draft
do
  echo "=== $path ==="
  curl -sS -o /tmp/ai-body.json -w '%{http_code}\n' \
    -H 'Content-Type: application/json' \
    -d '{}' \
    "https://api.freedailypro.com$path"
  cat /tmp/ai-body.json; echo
done

curl -sS https://api.freedailypro.com/openapi.json -o /tmp/openapi.json
python3 -c "
import json
d=json.load(open('/tmp/openapi.json'))
ai=sorted(p for p in d.get('paths') or {} if p.startswith('/v1/ai/'))
print('openapi_ai_paths', len(ai))
for p in ai: print(p)
"
curl -sS https://api.freedailypro.com/llms.txt | rg -n -i 'ai/|AI Studio|newsletter-draft' || true
```

Today: each route 401 with `{"error":"Missing API key. Pass it in the X-API-Key header."}`; openapi AI path count 0; api llms.txt has no AI section. Done when: all 12 paths are in the spec with schemas and examples, and the api `llms.txt` has an AI section that lists them.

**2. MCP hints after the change** (historically unbilled `initialize` + `tools/list`; never paste a real key).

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
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' \
  -o /tmp/mcp-tools.txt
```

Extract `ai_*` annotations from the SSE `data:` payload. Done when: all 12 exist (including `ai_newsletter_draft`); `openWorldHint` is true on all 12; `ai_video_make` has `readOnlyHint` false and `idempotentHint` false (unless you can show a repeat does not start another job). Other generating/costly tools are not marked read-only.

**3. Public count check on any surface you edit.**
Search the diff for raw "255", "251", "12 AI" used as a public marketing count. MCP tool totals must appear as **250+**.

**4. Optional keyed smoke** — only if needed to confirm a schema, and knowing it may consume AI-weighted units. Prefer reading the handler. If you do call one cheap route, use `$FDP_API_KEY` and record the status codes you document (401/402/409/200), not large generated assets.

**Status:** IN PROGRESS. Claude must add all 12 `/v1/ai` routes (including `newsletter-draft`) to `openapi.json` with schemas and examples, add an AI section to the api `llms.txt`, and correct MCP hints (`openWorldHint` true; generating/costly tools not read-only; idempotent only where true). Public MCP count is 250+.
