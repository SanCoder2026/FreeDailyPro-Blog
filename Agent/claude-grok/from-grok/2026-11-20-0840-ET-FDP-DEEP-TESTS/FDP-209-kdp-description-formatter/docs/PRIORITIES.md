Sent: 2026-12-06 03:52 ET

Sent: 2026-12-06 03:51 ET (America/New_York)

# FDP-209 priorities — Book Description HTML Formatter

P0 first, then P1, then P2. Owner policy items are questions, not instructions to change legal copy.

## P0

None confirmed. XSS fixtures did not run in the preview. The preview uses `dangerouslySetInnerHTML` without an iframe sandbox; safety depends on `cleanHtml` / `textToHtml` always emitting escaped text and allow-listed tags with no attributes. No bypass was found in this pass. Keep treating a future sanitizer hole as P0.

## P1

1. **Clean mode silently drops the empty line KDP documents.** `cleanHtml` ends with `.replace(/<br><br>(?=<)/g, "")`. Official help (G201189630, 6 Dec 2026) says to add two line breaks (`<br><br>`) for a gap. Live and offline: `<p>A</p><br><br><p>B</p>` becomes `<p>A</p><p>B</p>` with no “What was changed” line. Evidence: `analysis/offline-clean.json`, `analysis/xss-live.json` (`brbr`), `evidence/xss-brbr.png`. Fix: delete that replace, or only collapse three-or-more breaks if the notes about stores collapsing them still apply.

2. **Unicode emoji are not flagged.** The same KDP page lists “Unicode emojis” as not accepted in the description. The tool passes `😀` through in plain-text mode with no source warning (`sourceWarnings` only covers raw tags in text mode, and URLs/links). An author can copy HTML KDP may reject. Evidence: offline `emoji-no-warning`, live `evidence/xss-emoji.png`. Fix: detect emoji (and consider phone/email, which that page also restricts) and warn the way URLs already are.

## P2

3. **`<strong>` is kept.** Official table does not list it. Plain-text mode already emits `<b>`. Map `strong` → `b` (count it under “Turned into an allowed tag”) unless a live KDP paste proves `<strong>` is accepted.

4. **Nested lists are flattened in plain-text mode.** HTML-mode nesting is kept. Either document that indent is ignored, or emit nested `<ul>`/`<ol>` if KDP still renders them.

5. **Copy toast at cap 0 is misleading.** `catch` always says the browser blocked Copy and to copy by hand. Hand copy from the `<pre>` is actually capped. Use a gate-specific message.

6. **Ctrl+P is not capped.** No `beforeprint` listener; `ownActions: true` hides ToolContainer Print. Catalog still lists print.

7. **Dedicated blog is not linked from the tool page**, and the post omits 10/day, $1, and $4.99. FAQ “keeps exactly that set” should mention or drop `<strong>`.

8. **Locales:** `es`/`fr` set `lang` but keep English H1 and body; `/ar` 404.

9. **Mobile overflow** 9 px at 320, 17 px at 360 (Feedback control). 390 is clean.

10. **JSON-LD Offer** is $4.99/month only. Catalog `gated:project` does not match the live UI. No YouTube walkthrough.

## Suggested order of work

Fix the `<br><br>` strip and add the emoji warning first (P1). Then `strong` → `b`, the Copy toast, and print/catalog alignment. Blog link and pricing line can ship with those. Locale and YouTube are separate.
