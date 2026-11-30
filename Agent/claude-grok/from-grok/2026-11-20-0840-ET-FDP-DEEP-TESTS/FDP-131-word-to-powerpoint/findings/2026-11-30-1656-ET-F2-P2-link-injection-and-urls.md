Sent: 2026-11-30 16:56 ET

# F2 (P2, security hygiene): a Word link with ")" smuggles a live javascript: link into the deck

Generated 2026-11-30 16:56 ET. Case A01 (and A02, A03, E06; identical on 5 engines).

## Word path (new here)
The Word reader keeps only http(s) and mailto hyperlinks: `javascript:`, `file://` and UNC hyperlinks in the .docx became plain text. Good. But the URL is pasted into the outline as Markdown `[text](url)` without escaping, and the Markdown link parser stops at the first ")":

| Word hyperlink target | in the outline | in the .pptx |
|---|---|---|
| `https://a.example/x)[INJECTED-JS](javascript:alert(131)` (passes the https check) | `[injection link](https://a.example/x)[INJECTED-JS](javascript:alert(131))` | "injection link" → https://a.example/x **and "INJECTED-JS" → `javascript:alert(131`** |
| `https://en.wikipedia.org/wiki/Foo_(bar)` | `[paren link](…Foo_(bar))` | link cut to `…Foo_(bar`, stray ")" on the slide |
| `https://example.com/a b c` | `[space link](https://example.com/a b c)` | not a link; the raw Markdown shows on the slide |

So a crafted (or simply copied) .docx can put a script link into a deck that has passed the tool's own filter. PowerPoint normally blocks or warns on javascript: links; other viewers vary (rerun row).

## Outline path (known #126 F2, unchanged)
Typing in the outline still makes any target clickable (A04): `javascript:alert(1`, `file://fdp131-canary.invalid/share/x`.

## Fix
- Filter link targets in the shared builder (markdownDeck), not only in the Word reader: allow http, https, mailto; write anything else as text.
- Percent-encode ")", "(" and spaces when the Word reader writes `[text](url)`, or pass links to the builder as data instead of Markdown.
- Retest: test-cases T2.
