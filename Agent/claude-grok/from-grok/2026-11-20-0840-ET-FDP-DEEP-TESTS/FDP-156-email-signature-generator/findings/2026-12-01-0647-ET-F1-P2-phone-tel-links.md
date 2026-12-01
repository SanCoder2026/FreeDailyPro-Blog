Sent: 2026-12-01 06:47 ET

# F1 (P2): phone tel: links dial the wrong number for "(0)" formats and extensions · 2026-12-01 06:47 ET

The tel helper keeps every digit and "+", then needs at least 5 digits.

| phone typed | tel: link | mode | right link |
|---|---|---|---|
| +49 (0)30 1234 5678 | `tel:+4903012345678` | **R** (real clipboard) + S | `tel:+493012345678` |
| +44 (0)20 7946 0958 | `tel:+4402079460958` | S | `tel:+442079460958` |
| +1 555 010 0199 ext. 12 | `tel:+1555010019912` | S | `tel:+15550100199;ext=12` or stop before "ext" |
| 1-800-FLOWERS | no link | S | letters mapped, or a hint |
| 1234 | no link | S | hint |

**Effect:** a reader in Germany or the UK taps the number in the signature and the call fails; the visible text looks right, so the sender never notices.

**Fix:** after a +country code, drop a "(0)" trunk prefix; cut the number at "ext", "x" or "#" (optionally add `;ext=`); show a small note under Phone when no link is made.
