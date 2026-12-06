Sent: 2026-12-06 12:43 ET

# Typo set on Start / End (text, not type=number)

`parseMinSec`: if the string has a colon, parse minutes and seconds with parseFloat; otherwise parseFloat the whole string as seconds.

Observed on a 5 s file (Start typo, End 0:05, 500 ms debounce):

- 4.200 → accepted as 0:04.2 (4.2 s, in range). No error.
- 1e9 → parseFloat scientific → start 16666666:40, error “past the end of the audio, which is 0:05 long.”
- 10-20 → parseFloat stops at the hyphen → 0:10, same past-end error.
- 49,99 → parseFloat stops at the comma → 0:49, same past-end error.
- -1 → “Times cannot be negative.”
- 7.5 → 0:07.5, past-end error.

No crash. Invalid values are not written into the range. 1e9 / 10-20 / 49,99 are not rejected as “not a time,” only as past-end, because parseFloat accepts a prefix.
