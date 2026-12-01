Sent: 2026-12-01 14:48 ET

# F3 — P2: parsed rows are not kept; CSV and Ctrl+P

## Persist

Parsed rows are React `useState` only. After two rows (Blue Door $23.27 and the CJK paste) a reload showed **0 rows**. Try a sample loads **Project: Sample offsite** and the pass-key warning, with **no receipt rows**.

FAQ / privacy: "The project is erased when you close the tab unless you save the project file" and "Where do the rows go? Add them to your project… unless you save the project file." Add writes expenses into the project (and costs a use, locked at 0). Un-added parse rows would still be missing from a saved file. Save at 0 shows the cap dialog ("Your input stays where it is, but downloading needs a pass") so a guest at 0 cannot save.

## Formats

No official PDF, Excel, Word or Copy. CSV is `ft("expenses", …)`: UTF-8 BOM, CRLF, shared formula guard (prefix `'` when a string starts with `= + - @` or tab/CR), expense columns (ID, Date, Description, Type, Category, Vendor, Amount, Currency, Tax type, Tax rate %, Tax included, …). Numbers stay numbers. A formula vendor typed by the user would be escaped (sim CSV: `"'=HYPERLINK(""http://evil.example"",""x"")"`). CJK is text, not an image. Real trial CSV was not captured (pool at 0).

## Ctrl+P

At 0 remaining, print produced a 3-page Letter PDF of the live page: three rows (Blue Door $17.53 tax $1.03; empty vendor $10; vendor "Total 1200" / $1200), **Totals: $1,227.53** (17.53+10+1200, independent match), Add / CSV buttons, project bar and the **full pass-key warning**. No "Created with FreeDailyPro.com" mark. Card last-4 `4242` from the paste text was not on the printed fields. This is the same at-0 print bypass as earlier tools, on a page that otherwise locks CSV.

## Suggested direction

Say clearly that rows are added to the project only after **Add N to my project**, and that Save cannot keep rows that were not added. Do not imply that Save is available when the pool is at 0. Keep the CSV guards. Do not use the word "free" or "works offline" in new copy.
