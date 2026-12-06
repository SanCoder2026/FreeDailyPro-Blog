Sent: 2026-12-06 03:43 ET

Sent: 2026-12-06 03:42 ET (America/New_York)

# FDP-208 ISBN Checker and Converter — priorities

Live URL: https://www.freedailypro.com/tool/isbn-checker
Professional tool, 10 trial uses/day, $1 Day Pass, $4.99 monthly. Guest test 6 Dec 2026, America/New_York.

No confirmed P0. Official site downloads and remain ≥ 1 charging were GATED after a short-lived Firefox window that showed 10 remaining.

## P1 — fix first

1. **A 979-0 ISMN-range code is labelled Valid ISBN-13.** `9790123456785` passes the EAN check, is shown as valid, and a barcode can be downloaded. 979-0 is not an ISBN registration group (absent from the live RangeMessage). Reject it, or label it as an ISMN / not an ISBN, and do not offer an “ISBN” barcode. Evidence: `evidence/ismn-9790.png`.

2. **Hyphenation is behind the live RangeMessage.** Table date 2026-10-30; live file 6 Dec 2026 differs in 11 groups. Concrete misses: `9783045000006` hyphenated 978-3-04-500000-6 but live 978-3 0450000–0499999 is unassigned; `9788115000009` hyphenated 978-81-15-00000-9 but live registrant length is 5 (978-81-15000-00-9). Regenerate `isbnRanges.generated.ts` from the current RangeMessage and say how often it will be refreshed. Evidence: `analysis/range-diff.json`, `evidence/stale-978-3-hyphen.png`.

## P2 — next

3. **FAQ hyphenation wording** still says “the English groups and several large groups.” The engine has all 287 groups. Update the FAQ and mention the RangeMessage date.

4. **ISBN blog** examples match, but it does not state 10 uses/day or $1 / $4.99. The tool page links other posts, not `/blog/validate-isbn-10-and-13-check-digits`.

5. **Mobile overflow** 9 px at 320, 17 px at 360 (390 is 0).

6. **Locales.** `/es` and `/fr` set `lang` but the body stays English. `/ar` 404s.

7. **JSON-LD Offer** lists $4.99 / month only, not the $1 Day Pass.

8. **No product YouTube video.**

9. **Save book project** works at 0 remaining and is unmetered. **Ctrl+P** does not open the cap dialog. Owner-policy questions; same pattern as #206/#207.

10. **CSV** leaves `-1` unquoted. Other `= + @` and `-HYPERLINK` cases are prefixed.

11. **Unicode digits** are rejected (no NFKC fold). Reasonable, but a fold-or-explain message would be kinder.

12. **Code-level charging / mark risk** when remain ≥ 1: `logUsageNow` then ToolPage `downloadBlob` may log twice; the trial mark may sit in a barcode quiet zone. Unverified.

## Enhancements (not defects)

- Optional title lookup would overlap isbnsearch and must be disclosed if any ISBN leaves the device.
- 979-10/11/12/13 and 979-8 already hyphenate when the range is assigned; keep those.

## Do not

- Do not merge this tool with #202, #203, or the Code 128 Barcode Generator.
- Do not remove the tool.
- Do not treat a 979-0 “Valid ISBN-13” result as a pass because a smaller range note is also shown.
- Do not treat open-at-0 as a double charge.
