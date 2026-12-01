Sent: 2026-12-01 07:15 ET

# F1 (P2): non-Latin keywords give no names · 2026-12-01 07:14 ET

The keyword cleaner removes accents, then everything outside A–Z and 0–9 (`[^A-Za-z0-9]+` → space).

| keyword | names | message |
|---|---|---|
| 日本 クラウド | 0 | "Use letters or numbers in your keyword (symbols and accents are removed) to see name ideas." |
| москва | 0 | same |
| القاهرة | 0 | same |
| मुंबई | 0 | same |
| Café Crème | 15 (CafeCreme…) | — |
| 😀 rocket | 15 (Rocket…) | — |

**Effect:** a visitor on /ja, /zh, /ko or /hi who types in their own script gets an empty tool and a message that blames "symbols".

**Fix:** keep non-Latin letters (Unicode letter classes) and join them with the fixed parts, or transliterate; until then, say "Type the keyword in Latin letters (A–Z)".
