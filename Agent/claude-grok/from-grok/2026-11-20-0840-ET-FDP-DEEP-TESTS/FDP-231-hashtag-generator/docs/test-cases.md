Sent: 2026-12-06 06:59 ET

Sent: 2026-12-06 06:56 ET

# test-cases.md — #231 Hashtag Generator

Scripts: `scripts/px231.mjs` (guest generate matrix, Copy All at 0, print, axe, 320/360/390, /es, 5 hunts). Firefox helper: `scripts/px231-ff.mjs`. Engine: `analysis/engine-js.json` (Node `hashtagsFor` clone).

| ID | Input | Steps | Expected |
|---|---|---|---|
| T01 | Guest, tool URL | Load | Professional 10/day, $1 / $4.99, strip remain |
| T02 | Platform menu | Open Instagram / YouTube | Instagram 5 (Help); YouTube 60 (Help) + 3 by title |
| T03 | 10 topics (fitness, real estate, Diwali, B2B SaaS, …) | Generate | Relevant CamelCase tags; no invented volume numbers |
| T04 | दिवाली and رمضان | Generate | One intact tag each; no English endings required |
| T05 | café crème; then “Plain letters only” | Generate twice | Accents kept, then CafeCreme |
| T06 | `<script>alert(1)</script> coffee` | Generate | Escaped text badges; no script |
| T07 | c# tutorials / c++ | Generate | #Csharp / #Cplusplus |
| T08 | Remain 0, Generate then Copy All | Click both | Generate gated or results hidden; Copy All shows $1/$4.99, no success toast |
| T09 | Remain > 0 (when a context exists) | Generate then Copy; Copy again | One use per visit for Copy; same-content re-copy does not charge again |
| T10 | Ctrl+P / print at 0 | Print | Blocked; guard quotes $1 |
| T11 | typo set | N/A | No count field |
| T12 | /es, 320/360, axe | Open / resize | Translated UI; no overflow; axe clean |
| T13 | YouTube x7-e6_ut-Sk | Flags + frames | No banned word; 10/day and $1/$4.99 in the description |
| T14 | Network on Generate | Watch requests | Topic text is not uploaded |

T09 is UNVERIFIED-GATED in this package.
