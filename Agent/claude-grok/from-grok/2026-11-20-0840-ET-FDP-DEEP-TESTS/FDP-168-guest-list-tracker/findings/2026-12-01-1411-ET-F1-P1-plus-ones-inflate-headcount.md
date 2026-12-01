Sent: 2026-12-01 14:12 ET

# F1 — P1 — Plus-ones typos inflate People coming

The plus-ones box and the CSV / Open parsers can turn a typo into a large whole number. People coming then includes that number. The page tells organisers to use People coming (and the room and diet tiles) before quoting a hotel or a caterer. A wrong headcount handed on is P1.

## Live plus-ones box (confirmed 14:03 ET)

The handler keeps digits only, then keeps the first three, then caps at 1,000:

`value.replace(/\D/g, "").slice(0, 3)` then `Math.min(Number(l), 1e3)`.

On a single Confirmed guest named Alpha, the cards were:

| Typed | Shown | People coming (1 + plus-ones) |
|---|---|---|
| 4.200 | 420 | 421 |
| 7.5 | 75 | 76 |
| 1e9 | 19 | 20 |
| 1,5 | 15 | 16 |
| 49,99 | 499 | 500 |
| 10-20 | 102 | 103 |
| -3 | 3 | 4 |
| 0 | 0 | 1 |
| abc | (empty) | 1 |
| 8 | 8 | 9 |
| 999 | 999 | 1000 |
| 1000 | 100 (first three digits) | 101 |

`49,99` becoming 499 is the same family as #167, where `49,99` on a type=number box became 4999. `1e9` becoming 19 is the same family as #165, where plus-ones `1e9` became 19 on Open.

## Import and Open (different parser, same harm)

CSV import and Open project run plus-ones through useProject `N()` then `re()` (must be a whole number between 0 and 100,000). `N()` strips every character except digits, dots and commas. Live results:

- `5:30` imported as **530** plus-ones, no warning. People coming on that row became 531. Same bare `5:30` family as #166's time import.
- `1e9` imported and opened as **19**, no warning. On Open of `fixtures/odd-saved.fdp-project.json`, guest "Ok" showed 19 plus-ones and People coming was 25 (20 from that row plus four other confirmed/attended rows). This **reproduces** #165.
- `49,99`, `4.200` and `1,5` were rejected as "must be a whole number, so it was left blank" (safer than the live box).
- A negative `-3` on Open was left blank.

So European decimals are often rejected on import, but `5:30` and `1e9` are accepted and inflate the headcount.

## Independent check

People coming is only Confirmed and Attended, each as `1 + (plusOnes ?? 0)`. Status tiles count rows, not plus-ones. On a well-formed built list (Alpha confirmed +2, Beta attended +0, Gamma invited +2, Delta declined +1, Epsilon waitlist +0) the cards were Confirmed 1, Invited 1, Waitlist 1, Declined 1, People coming 4 — matching the independent total. Attended is in People coming and in the reply dropdown, but it has no status tile (marking Attended takes the row off Confirmed).

## FAQ gap

The FAQ "Why can't I type letters into the plus-ones box?" says the box "removes anything that is not a digit as you type, so a stray character cannot quietly turn the count into zero." The typo does not become zero; it becomes a larger headcount.

## Suggested visible copy

Plus-ones FAQ: "The plus-ones box keeps digits only. A typo such as 4.200 is stored as 420 and changes People coming. Enter a whole number of extra people (0 if they are coming alone)."

Import: "Plus-ones must be a whole number. Values such as 5:30 or 1e9 are not party sizes and should be rejected, not turned into 530 or 19."
