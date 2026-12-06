Sent: 2026-12-06 12:59 ET

# Shell and when a use is logged

Own component `EmojiUnicodeConverter` (`EmojiUnicodeConverter-DGegRAQf.js`). Not a shared ffmpeg / VideoEditTool / useMediaJob shell. It sits on `ToolPage` plus `UsageAndUpgradeStrip` and `copyText`. Official tag: `absorbable:text`.

The textarea is pre-filled with `😀🚀❤️`. `useMemo(() => O(e), [e])` re-encodes on every keystroke. There is no Convert button. Official names come from a lazy `import("./compact-yUvgKgo9.js")` (emoji hexcode → label, including skins; FE0F is stripped or added when looking up).

`logUsageNow` is called only from the copy handler:

```
const { logUsageNow: h } = A();
const T = async o => { await h("copy") && L(o, "Copied to clipboard"); };
```

`logUsageNow("copy")` is the shared `tryUse()` path (the string `"copy"` is only the blocked-reason label). If uses remain, a Copy click would call `usage.log`. At remain 0 it should return blocked and not copy. Typing does not log a use.

The cap therefore runs at Copy, **after** the full output is already on the page. Default examples make that visible on first load with 0 remaining, with no typing and no Copy click. Item (c) is a P1 (full output).

Encode algorithm (local Node oracle, same as the bundle):
- Split with `Intl.Segmenter({ granularity: "grapheme" })`, drop bare newlines, then `Array.from` for code points.
- `U+XXXX`, `&#N;`, `&#xXXXX;`, JS `\uXXXX` / `\u{XXXXX}`, JS UTF-16 pairs, CSS `\HEX ` (space-terminated), Python `\uXXXX` / `\U00XXXXXX`, UTF-8 space-separated hex bytes, `hexcode` joined with `-`.
