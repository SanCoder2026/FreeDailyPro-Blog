Sent: 2026-12-06 12:59 ET

# Local correctness (Node Intl.Segmenter + the same encode; no tool uses)

All of the following were computed offline in `scripts` / `analysis/local-encodings.json`. Live default cards for 😀🚀❤️ matched exactly (U+, HTML decimal/hex, JS, UTF-16 pairs, CSS, Python, UTF-8, “2 code points joined into one character” on ❤️, names Grinning Face / Rocket / Red Heart).

| Case | Graphemes | Notes |
|---|---|---|
| 😀🚀❤️ (default) | 3 | ❤️ stays U+2764 U+FE0F as one character. Matches live. |
| Family ZWJ 👨‍👩‍👧‍👦 | 1 | All four people + three U+200D listed on one card. |
| Profession 👩‍🚀 | 1 | U+1F469 U+200D U+1F680 |
| Skin tone 👍🏽 | 1 | U+1F44D U+1F3FD |
| Flag 🇺🇸 | 1 | U+1F1FA U+1F1F8 (regional indicators) |
| Keycap 1️⃣ | 1 | U+0031 U+FE0F U+20E3 |
| ❤ vs ❤️ | 1 each | Text-style vs emoji-style (FE0F) distinguished. |
| Surrogate 😀 | 1 | JS `\u{1F600}` and pairs `\uD83D\uDE00`; Python `\U0001F600`; UTF-8 `F0 9F 98 80` |
| “A😀” | 2 | ASCII and emoji split correctly. |
| Lone U+D800 | n/a | JS can hold it. Code point is U+D800, but `TextEncoder` writes UTF-8 `EF BF BD` (replacement). The two columns disagree. Not typed into the live tool. |
| U+110000 | n/a | `String.fromCodePoint` throws; cannot be a character. |
| Malformed `&#x;` | 4 chars | Encode-only: treated as `&` `#` `x` `;`, not decoded. |
| 200 × 😀 | 200 | No truncation in the encoder. |

There is no decode / round-trip path (no “paste U+ or &#x; and get the emoji”). Invalid code-point *strings* are therefore not a live input mode.
